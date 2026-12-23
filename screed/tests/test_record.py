from __future__ import absolute_import, unicode_literals, print_function
import copy
import pickle
from screed import Record
import screed
from . import screed_tst_utils as utils
import pytest


def test_create_quality_none():
    r = Record(name='foo', sequence='ATGACG', quality=None)
    assert not hasattr(r, 'quality')


def test_len():
    r = Record(name='foo', sequence='ATGACG')
    assert len(r) == 6


# copied over from khmer tests/test_read_parsers.py
def test_read_type_basic():
    name = "895:1:1:1246:14654 1:N:0:NNNNN"
    sequence = "ACGT"
    r = Record(name, sequence)

    assert r.name == name
    assert r.sequence == sequence
    assert not hasattr(r, 'quality'), x
    assert not hasattr(r, 'annotations'), x


# copied over from khmer tests/test_read_parsers.py
def test_read_type_attributes():
    r = Record(sequence='ACGT', quality='good', name='1234', annotations='ann')
    assert r.sequence == 'ACGT'
    assert r.quality == 'good'
    assert r.name == '1234'
    assert r.annotations == 'ann'


def test_deepcopy_empty_record():
    r = Record()
    copied = copy.deepcopy(r)
    assert isinstance(copied, Record)
    assert copied is not r
    assert copied == r
    copied['name'] = 'mutated'
    assert 'name' not in r


def test_deepcopy_populated_record():
    r = Record(name='seq1', sequence='ACGT', quality='IIII', tags=['a', 'b'])
    copied = copy.deepcopy(r)
    assert isinstance(copied, Record)
    assert copied is not r
    assert copied == r
    assert copied.name == 'seq1'
    assert copied.sequence == 'ACGT'
    assert copied.quality == 'IIII'
    copied.tags.append('c')
    assert r.tags == ['a', 'b']


def test_deepcopy_self_referential_record():
    r = Record(name='cycle', sequence='ACGT')
    r['self'] = r
    copied = copy.deepcopy(r)
    assert copied is not r
    assert copied['self'] is copied


def test_copy_record():
    r = Record(name='seq1', sequence='ACGT', tags=['a'])
    copied = copy.copy(r)
    assert isinstance(copied, Record)
    assert copied is not r
    assert copied == r
    copied['name'] = 'seq2'
    assert r.name == 'seq1'
    assert copied.tags is r.tags


def test_pickle_record():
    empty = Record()
    restored_empty = pickle.loads(pickle.dumps(empty))
    assert isinstance(restored_empty, Record)
    assert restored_empty == empty

    populated = Record(name='seq1', sequence='ACGT', quality='IIII')
    restored = pickle.loads(pickle.dumps(populated))
    assert isinstance(restored, Record)
    assert restored == populated
    assert restored.name == 'seq1'
    assert restored.sequence == 'ACGT'
    assert restored.quality == 'IIII'


def test_deepcopy_streamed_records():
    for fname in ('test.fa', 'test.fastq'):
        path = utils.get_test_data(fname)
        with screed.open(path) as records:
            first = next(records)
        copied = copy.deepcopy(first)
        assert copied is not first
        assert copied == first
        assert copied.name == first.name
        assert copied.sequence == first.sequence
