from mininet.net import Mininet
from mininet.node import RemoteController, OVSSwitch
from mininet.cli import CLI
from mininet.log import setLogLevel, info

def run():
    setLogLevel('info')
    net = Mininet(controller=RemoteController, switch=OVSSwitch)

    # Add remote POX controller
    c0 = net.addController('c0', controller=RemoteController,
                           ip='127.0.0.1', port=6633)

    # Add 3 switches
    s1 = net.addSwitch('s1')
    s2 = net.addSwitch('s2')
    s3 = net.addSwitch('s3')

    # Add 3 hosts with static IPs
    h1 = net.addHost('h1', ip='10.0.0.1/24')
    h2 = net.addHost('h2', ip='10.0.0.2/24')
    h3 = net.addHost('h3', ip='10.0.0.3/24')

    # Links: h1-s1-s2-s3-h3, h2-s2
    net.addLink(h1, s1)  # s1-port1 <-> h1
    net.addLink(s1, s2)  # s1-port2 <-> s2-port1
    net.addLink(s2, s3)  # s2-port2 <-> s3-port1
    net.addLink(h2, s2)  # s2-port3 <-> h2
    net.addLink(h3, s3)  # s3-port2 <-> h3

    net.start()
    info('\n*** Topology started. Entering CLI.\n')
    CLI(net)
    net.stop()

if __name__ == '__main__':
    run()
