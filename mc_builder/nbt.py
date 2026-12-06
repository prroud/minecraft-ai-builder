"""Minimal gzip-compressed NBT writer for Java structure files"""

from __future__ import annotations

import gzip
import struct
from pathlib import Path
from .compiler import Block


TAG_END = 0
TAG_BYTE = 1
TAG_INT = 3
TAG_STRING = 8
TAG_LIST = 9
TAG_COMPOUND = 10


def _string(value: str) -> bytes:
    encoded = value.encode("utf-8")
    return struct.pack(">H", len(encoded)) + encoded


def _tag_header(kind: int, name: str) -> bytes:
    return bytes((kind,)) + _string(name)


def _int_tag(name: str, value: int) -> bytes:
    return _tag_header(TAG_INT, name) + struct.pack(">i", value)


def _string_tag(name: str, value: str) -> bytes:
    return _tag_header(TAG_STRING, name) + _string(value)


def _list_header(name: str, element_type: int, length: int) -> bytes:
    return _tag_header(TAG_LIST, name) + bytes((element_type,)) + struct.pack(">i", length)


def _int_list_payload(values: tuple[int, ...]) -> bytes:
    return bytes((TAG_INT,)) + struct.pack(">i", len(values)) + b"".join(struct.pack(">i", value) for value in values)


def _compound_payload(fields: bytes) -> bytes:
    return fields + bytes((TAG_END,))


def write_structure(path: Path, size: tuple[int, int, int], blocks: list[Block], data_version: int = 5023) -> None:
    palette_keys = sorted({(block.name, block.properties) for block in blocks})
    palette_index = {key: index for index, key in enumerate(palette_keys)}

    palette_payload = bytearray()
    for name, properties in palette_keys:
        # Minecraft Java 26.3 uses the lowercase Block State field names.
        fields = bytearray(_string_tag("id", name))
        if properties:
            props = bytearray()
            for key, value in properties:
                props.extend(_string_tag(key, value))
            fields.extend(_tag_header(TAG_COMPOUND, "properties"))
            fields.extend(_compound_payload(bytes(props)))
        palette_payload.extend(_compound_payload(bytes(fields)))

    block_payload = bytearray()
    for block in blocks:
        fields = bytearray()
        fields.extend(_tag_header(TAG_LIST, "pos"))
        fields.extend(_int_list_payload((block.x, block.y, block.z)))
        fields.extend(_int_tag("state", palette_index[(block.name, block.properties)]))
        block_payload.extend(_compound_payload(bytes(fields)))

    root = bytearray()
    root.extend(_int_tag("DataVersion", data_version))
    root.extend(_list_header("size", TAG_INT, 3))
    root.extend(struct.pack(">iii", *size))
    root.extend(_list_header("palette", TAG_COMPOUND, len(palette_keys)))
    root.extend(palette_payload)
    root.extend(_list_header("blocks", TAG_COMPOUND, len(blocks)))
    root.extend(block_payload)
    root.extend(_list_header("entities", TAG_COMPOUND, 0))

    nbt = bytes((TAG_COMPOUND,)) + _string("") + _compound_payload(bytes(root))
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("wb") as raw:
        with gzip.GzipFile(fileobj=raw, mode="wb", mtime=0) as compressed:
            compressed.write(nbt)
