import pytest
import skidl
from skidl import Net

from pcblib.power import decoupling


@pytest.fixture(autouse=True)
def reset_skidl():
    skidl.reset()
    yield
    skidl.reset()


def test_decoupling_places_requested_count():
    vdd = Net("VDD")
    gnd = Net("GND")
    caps = decoupling(vdd, gnd, count=3)
    assert len(caps) == 3


def test_decoupling_connects_pins_to_nets():
    vdd = Net("VDD")
    gnd = Net("GND")
    (cap,) = decoupling(vdd, gnd, value="10uF")
    assert cap.value == "10uF"
    assert cap[1].net is vdd
    assert cap[2].net is gnd
