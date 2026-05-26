from src.math_operations import add,sub,mul,div
def test_add():
    assert add(2,3)==5
    assert add(8,2)==10
    assert add(17,5)==22

def test_sub():
    assert sub(5,3)==2
    assert sub(5,2)==3
    assert sub(10,2)==8

def test_mul():
    assert mul(5,2)==10
    assert mul(10,2)==8
    
def test_div():
    assert div(8,4)==2
    assert div(4,2)==2
