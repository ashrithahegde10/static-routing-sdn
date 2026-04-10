Static Routing using SDN (Mininet)
## Project Title

Static Routing using SDN Controller (Controller-less Implementation using OpenFlow Rules)
## Problem Statement

Implement static routing paths using controller-installed flow rules. The objective is to manually define routing paths, install flow rules, validate packet delivery, document routing behavior, and perform regression testing to ensure consistency.
## Objectives

    Define a fixed routing path between hosts

    Manually install OpenFlow flow rules in switches

    Validate packet delivery using ping

    Observe and document network behavior

    Perform regression testing to verify consistency

## Tools & Technologies Used

    Mininet (Network Emulator)

    Open vSwitch (OVS)

    Ubuntu Linux (VM Environment)

    OpenFlow Protocol (ovs-ofctl commands)

##System Setup

    OS: Ubuntu (20.04 / 22.04)

    Virtual Machine: VirtualBox / VMware

    Mininet installed and verified

## Network Topology

h1 ---- s1 ---- s2 ---- h2

    h1 and h2 are hosts

    s1 and s2 are OpenFlow switches

    A single path is manually defined between hosts

##Steps to Execute
1. Clean previous Mininet setup

sudo mn -c

2. Create custom topology (topo.py)

from mininet.topo import Topo

class StaticTopo(Topo):
    def build(self):
        s1 = self.addSwitch('s1')
        s2 = self.addSwitch('s2')

        h1 = self.addHost('h1')
        h2 = self.addHost('h2')

        self.addLink(h1, s1)
        self.addLink(s1, s2)
        self.addLink(s2, h2)

topos = {'statictopo': (lambda: StaticTopo())}

3. Run Mininet without controller

sudo mn --custom topo.py --topo statictopo --controller=none

4. Initial Connectivity Test (Expected to Fail)

pingall

5. Install Static Flow Rules

sh ovs-ofctl add-flow s1 "priority=1,in_port=1,actions=output:2"
sh ovs-ofctl add-flow s1 "priority=1,in_port=2,actions=output:1"

sh ovs-ofctl add-flow s2 "priority=1,in_port=1,actions=output:2"
sh ovs-ofctl add-flow s2 "priority=1,in_port=2,actions=output:1"

6. Verify Flow Rules

sh ovs-ofctl dump-flows s1
sh ovs-ofctl dump-flows s2

7. Test Connectivity (Expected to Pass)

pingall

## Regression Testing
Step 1: Delete flow rules

sh ovs-ofctl del-flows s1
sh ovs-ofctl del-flows s2

Step 2: Test connectivity (Expected to Fail)

pingall

Step 3: Reinstall flow rules (same as before)
Step 4: Test connectivity (Expected to Pass)

pingall

## Observations

    Without flow rules, switches do not forward packets

    Manual flow rules enable communication between hosts

    The routing path is fixed and does not change dynamically

    Removing flow rules breaks connectivity

    Reinstalling rules restores connectivity successfully

## Results
Scenario	Result
Before flow rules	 Ping failed
After flow rules	 Ping successful
After deleting rules	 Ping failed
After reinstalling rules	 Ping successful
##Key Concepts

    Software Defined Networking (SDN)

    OpenFlow Protocol

    Flow Table (Match-Action rules)

    Static Routing

    Network Virtualization using Mininet

##Explanation

In this project, static routing is implemented by manually installing flow rules in OpenFlow switches using ovs-ofctl. Each switch forwards packets based on predefined match-action rules. No controller is used, and routing behavior is entirely dependent on installed rules, demonstrating SDN principles.
 Proof of Execution

Include the following screenshots:

    Mininet setup and topology

    Ping failure (before rules)

    Flow rule installation

    Flow table entries

    Ping success

    Regression testing (failure + recovery)

## References

    Mininet Documentation: https://mininet.org

    OpenFlow Switch Commands: ovs-ofctl manual

    Course Materials / Lab Manuals

## Conclusion

The project successfully demonstrates static routing using SDN concepts by manually installing flow rules. The experiment confirms that network behavior depends entirely on flow rules, and regression testing validates the consistency and reliability of the routing mechanism.
