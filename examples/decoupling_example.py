from skidl import Net, generate_netlist

from pcblib.power import decoupling

vcc = Net("VCC")
gnd = Net("GND")

decoupling(vcc, gnd, value="100nF", count=2)

generate_netlist(file_="decoupling_example.net")
