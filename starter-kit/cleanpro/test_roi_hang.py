"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    queue = LinkedQueue()
    queue.enqueue("A")
    queue.enqueue("B")
    queue.enqueue("C")

    assert queue.roi_hang("C") is True
    assert queue.to_list() == ["A", "B"]

    queue.enqueue("D")
    assert queue.to_list() == ["A", "B", "D"]
    assert queue.size() == 3


def test_roi_don_giat_dau_hang():
    queue = LinkedQueue()
    queue.enqueue("A")
    queue.enqueue("B")

    assert queue.roi_hang("A") is True
    assert queue.to_list() == ["B"]
    assert queue.dequeue() == "B"
    assert queue.is_empty()
    assert queue.size() == 0
