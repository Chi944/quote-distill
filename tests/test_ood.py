import importlib.util
import json
import shutil

import pytest

from quote_distill import ood
from quote_distill.checks import check_label


def _author():
    spec = importlib.util.spec_from_file_location("ood_author", ood.OOD_DIR / "author.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_committed_files_are_what_the_author_script_writes():
    docs = _author().DOCS
    assert len(docs) == 30
    assert sorted({d[1] for d in docs}) == ["AU", "MY", "NZ", "SG", "US"]
    for id_, _, _, _, body, label in docs:
        assert (ood.OOD_DIR / f"{id_}.doc.txt").read_text(encoding="utf-8") == body
        assert json.loads((ood.OOD_DIR / f"{id_}.label.json").read_text(encoding="utf-8")) == label


def test_every_label_passes_the_checks():
    for r in ood.load(ood.OOD_DIR):
        result = check_label(r["label"], r["text"], r["meta"]["locale"])
        assert result.keep, (r["id"], result.schema, result.provenance, result.unexpected)


def test_no_document_is_a_generator_or_seed_text():
    texts = {r["text"] for r in ood.load(ood.SEEDS_DIR)}
    assert not texts & {r["text"] for r in ood.load(ood.OOD_DIR)}


def test_export_writes_every_set(tmp_path):
    ood_path, oodb_path, oodc_path, seeds_path = ood.export(tmp_path)
    assert len(oodb_path.read_text(encoding="utf-8").splitlines()) == 30
    assert len(oodc_path.read_text(encoding="utf-8").splitlines()) == 30
    rows = [json.loads(line) for line in ood_path.open(encoding="utf-8")]
    assert len(rows) == 30 and {r["split"] for r in rows} == {"ood"}
    assert len(seeds_path.read_text(encoding="utf-8").splitlines()) == 5


def test_freeze_then_verify_catches_edits(tmp_path):
    folder = tmp_path / "ood"
    shutil.copytree(ood.OOD_DIR, folder)
    (folder / "MANIFEST.sha256").unlink(missing_ok=True)
    assert ood.verify(folder) and "not frozen" in ood.verify(folder)[0]
    ood.freeze(folder)
    assert ood.verify(folder) == []
    doc = folder / "ood-07.doc.txt"
    doc.write_text(doc.read_text(encoding="utf-8").replace("1,912.90", "1,912.99"), encoding="utf-8")
    assert ood.verify(folder) == ["ood-07: changed since the freeze"]


def test_predictions_must_cover_every_document(tmp_path):
    path = tmp_path / "p.jsonl"
    path.write_text(json.dumps({"id": "ood-01", "output": None, "latency_ms": 5.0}) + "\n", encoding="utf-8")
    preds, latency = ood.predictions(path, ["ood-01"])
    assert preds == {"ood-01": None} and latency == [5.0]
    with pytest.raises(ood.Refusal):
        ood.predictions(path, ["ood-01", "ood-02"])


def test_markers_appear_once_in_readme_and_doc():
    for path in (ood.README, ood.OOD_DOC):
        text = path.read_text(encoding="utf-8")
        assert text.count(ood.OOD_START) == 1 and text.count(ood.OOD_END) == 1


def test_retrained_rows_follow_the_published_ones():
    ids = [r["id"] for r in ood.load(ood.OOD_DIR)]
    rows = ood.systems_for("ood", ids, ood.ROOT / "results" / "ood", ood.ROOT / "results" / "v2")
    assert [s.key for s in rows] == ["tagger", "generative", "tagger-v2", "generative-v2"]
    assert rows[0].name.endswith(ood.PUBLISHED) and rows[2].name.endswith(" (v2 data)")
    assert rows[3].name.endswith(" (v2 data, live demo)")  # the demo's generative student


def test_several_retrained_folders_and_tagger_only_ones():
    ids = [r["id"] for r in ood.load(ood.OODB_DIR)]
    rows = ood.systems_for("ood-b", ids, ood.ROOT / "results" / "ood", [ood.ROOT / "results" / "v2", ood.ROOT / "results" / "v4"])
    assert [s.key for s in rows] == ["tagger", "generative", "tagger-v2", "generative-v2", "tagger-v4"]  # v4: tagger only
    live = [s.name for s in rows if s.name.endswith("live demo)")]
    assert live == [ood.NAMES["generative"] + " (v2 data, live demo)", ood.NAMES["tagger"] + " (v4 data, live demo)"]
    seeds = [r["id"] for r in ood.load(ood.SEEDS_DIR)]
    plain = ood.systems_for("seeds", seeds, ood.ROOT / "results" / "ood", None)
    assert [s.key for s in plain] == ["teacher", "tagger", "generative"] and plain[1].name == ood.NAMES["tagger"]


def test_set_b_is_new_and_held_out_from_training():
    from quote_distill.student.data import HELD_OUT_DIRS

    assert ood.OODB_DIR in HELD_OUT_DIRS
    b = ood.load(ood.OODB_DIR)
    assert len(b) == 30 and len({r["text"] for r in b}) == 30
    assert not {r["text"] for r in b} & {r["text"] for r in ood.load(ood.OOD_DIR)}
    assert sorted({r["meta"]["locale"] for r in b}) == ["AU", "MY", "NZ", "SG", "US"]


def test_set_b_author_script_matches_the_files():
    spec = importlib.util.spec_from_file_location("oodb_author", ood.OODB_DIR / "author.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert len(mod.DOCS) == 30
    for id_, _, _, _, body, label in mod.DOCS:
        assert (ood.OODB_DIR / f"{id_}.doc.txt").read_text(encoding="utf-8") == body
        assert json.loads((ood.OODB_DIR / f"{id_}.label.json").read_text(encoding="utf-8")) == label


def test_set_c_is_new_and_held_out_from_training():
    from quote_distill.student.data import HELD_OUT_DIRS

    assert ood.OODC_DIR in HELD_OUT_DIRS
    c = ood.load(ood.OODC_DIR)
    assert len(c) == 30 and len({r["text"] for r in c}) == 30
    earlier = {r["text"] for r in ood.load(ood.OOD_DIR) + ood.load(ood.OODB_DIR)}
    assert not {r["text"] for r in c} & earlier
    assert sorted({r["meta"]["locale"] for r in c}) == ["AU", "MY", "NZ", "SG", "US"]


def test_set_c_author_script_matches_the_files():
    spec = importlib.util.spec_from_file_location("oodc_author", ood.OODC_DIR / "author.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert len(mod.DOCS) == 30
    for id_, _, _, _, body, label in mod.DOCS:
        assert (ood.OODC_DIR / f"{id_}.doc.txt").read_text(encoding="utf-8") == body
        assert json.loads((ood.OODC_DIR / f"{id_}.label.json").read_text(encoding="utf-8")) == label
