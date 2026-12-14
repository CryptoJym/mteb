from mteb.abstasks import AbsTaskRetrieval
from mteb.abstasks.task_metadata import TaskMetadata


class WorkgradeNoteReranking(AbsTaskRetrieval):
    metadata = TaskMetadata(
        name="WorkgradeNoteReranking",
        description=(
            "Rank four synthetic customer notes for a request. Each of 90 accounts "
            "has one request about a current fact and three AI-written requests "
            "about an earlier rule, a related subject and an administrative detail. "
            "All four requests share the same candidates in the same order. "
            "Each note is relevant exactly once."
        ),
        reference="https://github.com/WorkgradeAI/workgrade-benchmarks/blob/note-study-2026-12-v1/studies/note-reranking/paper/STUDY.md",
        dataset={
            "path": "Cryptojim/workgrade-note-reranking",
            "revision": "d4cb9e5cb402d1cd0ffcb17acf622f96d9245848",
        },
        type="Reranking",
        category="t2t",
        modalities=["text"],
        eval_splits=["test"],
        eval_langs=["eng-Latn"],
        main_score="hit_rate_at_1",
        date=("2026-12-14", "2026-12-14"),
        domains=["Written"],
        task_subtypes=[],
        license="cc-by-4.0",
        annotations_creators="derived",
        dialect=[],
        sample_creation="multiple",
        bibtex_citation=r"""
@techreport{workgrade2026paired,
  title       = {When the First Choice Stays the Same: A Paired Reranking Study on 90 Synthetic Customer Accounts},
  author      = {{Workgrade Benchmarks by Utlyze}},
  institution = {Utlyze},
  year        = {2026},
  month       = dec,
  number      = {1.0},
  url         = {https://github.com/WorkgradeAI/workgrade-benchmarks/tree/note-study-2026-12-v1/studies/note-reranking/paper}
}
""",
        contributed_by="Workgrade Benchmarks by Utlyze",
    )
