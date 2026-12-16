
"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue."""

from hang_doi import LinkedQueue


def test_roi_khach_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("KH-01")
    q.enqueue("KH-02")
    q.enqueue("KH-03")

    assert q.roi_hang("KH-03") == True
    assert q.to_list() == ["KH-01", "KH-02"]
    assert q.size() == 2


def test_roi_khach_dau_hang():
    q = LinkedQueue()
    q.enqueue("KH-01")
    q.enqueue("KH-02")
    q.enqueue("KH-03")

    assert q.roi_hang("KH-01") == True
    assert q.to_list() == ["KH-02", "KH-03"]
    assert q.size() == 2
