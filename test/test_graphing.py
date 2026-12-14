"""Regression tests for graphs built from real EPMT operation data."""

from datetime import datetime, timedelta

import pytest
from epmt.orm import Job, Process, ReferenceModel, db_session, orm_create, orm_delete, orm_get

from epmt_dash.graphing import create_boxplot, data_gatherer_ops, gantt_me


GRAPH_JOBS = ("graph-model", "graph-sample", "graph-sample-2", "graph-sample-3")


@db_session
def create_graph_data():
    tag = {"op": "copy"}
    for duration, jobid in enumerate(GRAPH_JOBS, start=1):
        start = datetime(2026, 1, duration)
        end = start + timedelta(seconds=duration)
        job = orm_create(
            Job, jobid=jobid, start=start, end=end,
            info_dict={"post_processed": 1},
            proc_sums={"all_proc_tags": [tag]},
        )
        orm_create(
            Process, job=job, start=start, end=end, tags=tag,
            duration=duration * 1_000_000, cpu_time=duration, threads_sums={},
        )
    model = orm_create(
        ReferenceModel, name="graph-reference", computed={},
        jobs=[orm_get(Job, "graph-model")],
    )
    return model.id


@pytest.fixture(scope="module")
def graph_data():
    model_id = create_graph_data()
    yield
    clear_graph_data(model_id)


@db_session
def clear_graph_data(model_id):
    orm_delete(orm_get(ReferenceModel, model_id))
    for jobid in GRAPH_JOBS:
        orm_delete(orm_get(Job, jobid))


def test_operations_keep_rows_from_both_jobs(graph_data):
    operations = data_gatherer_ops(
        jobs=["graph-sample", "graph-model"], tag_value={"op": "copy"},
    )

    assert operations["jobid"].tolist() == ["graph-sample", "graph-model"]
    assert operations["duration"].tolist() == [2_000_000, 1_000_000]


def test_gantt_keeps_both_intervals_in_time_order(graph_data):
    timeline, _, _ = gantt_me(jobs=["graph-sample", "graph-model"], gtags=["op:copy"])

    assert timeline["Start"].tolist() == [datetime(2026, 1, 1), datetime(2026, 1, 2)]
    assert timeline["Finish"].tolist() == [
        datetime(2026, 1, 1, 0, 0, 1), datetime(2026, 1, 2, 0, 0, 2),
    ]
    assert timeline["Resource"].tolist() == ["copy", "copy"]


def test_boxplot_keeps_reference_and_sample_values(graph_data):
    graph = create_boxplot(
        jobs=["graph-sample"], model="graph-reference", tags={"op": "copy"},
    )
    reference, sample = graph.figure.data

    assert reference.type == "box"
    assert list(reference.x) == [1]
    assert sample.name == "graph-sample"
    assert list(sample.x) == [2]


def test_boxplot_normalizes_reference_and_three_samples(graph_data):
    graph = create_boxplot(
        jobs=list(GRAPH_JOBS[1:]), model="graph-reference",
        normalize="True", tags={"op": "copy"},
    )
    reference, *samples = graph.figure.data

    assert graph.figure.layout.xaxis.title.text == "cpu_time_normalized"
    assert list(reference.x) == pytest.approx([-1.161895])
    assert {trace.name: trace.x[0] for trace in samples} == pytest.approx({
        "graph-sample": -0.3872983346,
        "graph-sample-2": 0.3872983346,
        "graph-sample-3": 1.1618950039,
    })
