import socket
import pytest
import scanner
from scanner import scan_target


def test_scan_invalid_host(monkeypatch):
    # socket.gethostbyname will raise an error for invalid hostnames
    monkeypatch.setattr('socket.gethostbyname', lambda x: (_ for _ in ()).throw(socket.error('not found')))
    result = scan_target('not_a_real_host')
    assert 'error' in result
    assert 'Invalid target' in result['error']


def test_scan_no_nmap(monkeypatch):
    # simulate nmap not installed by setting the module attribute to None
    monkeypatch.setattr(scanner, 'nmap', None)
    result = scan_target('127.0.0.1')
    assert 'error' in result
    assert 'python-nmap package is not installed' in result['error']
