from pyomd.metadata import NoteMetadata


CONTENT = "---\ntags: [a, b]\n---\nbody\nstatus:: done\n"


def test_note_metadata_is_dict_like():
    nm = NoteMetadata(CONTENT)
    assert list(nm) == ["tags", "status"]
    assert nm.keys() == ["tags", "status"]
    assert nm.values() == [nm.get("tags"), nm.get("status")]
    assert dict(nm.items()) == {"tags": nm.get("tags"), "status": nm.get("status")}
    assert len(nm) == 2
    assert "status" in nm
    assert "nope" not in nm
