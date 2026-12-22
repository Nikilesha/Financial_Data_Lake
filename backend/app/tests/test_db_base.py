from backend.app.db.base import Base

def test_base_is_valid():
    assert Base.metadata is not None
    assert len(Base.metadata.tables) == 10