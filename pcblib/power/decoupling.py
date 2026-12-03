from skidl import Part


def decoupling(
    vdd,
    gnd,
    value="100nF",
    count=1,
    footprint="Capacitor_SMD:C_0603_1608Metric",
):
    """Place `count` decoupling capacitors between `vdd` and `gnd`."""
    caps = []
    for _ in range(count):
        cap = Part("Device", "C", value=value, footprint=footprint)
        cap[1] += vdd
        cap[2] += gnd
        caps.append(cap)
    return caps
