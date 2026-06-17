import pytest
from pathlib import Path
from app.parsers.txt_parser import TxtParser
from app.parsers.md_parser import MdParser

def test_txt_parser(tmp_path):
    d = tmp_path / "test"
    d.mkdir()
    p = d / "hello.txt"
    p.write_text("Hello World", encoding="utf-8")
    
    parser = TxtParser()
    content = parser.parse(p)
    assert content == "Hello World"

def test_md_parser(tmp_path):
    d = tmp_path / "test"
    d.mkdir()
    p = d / "test.md"
    p.write_text("# Hello\n\nThis is **bold**.", encoding="utf-8")
    
    parser = MdParser()
    content = parser.parse(p)
    assert "Hello" in content
    assert "This is bold." in content
