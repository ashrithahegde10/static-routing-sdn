from pox.core import core
from pox.lib.util import dpidToStr
import pox.openflow.libopenflow_01 as of

log = core.getLogger()

# Static routing table: (switch_dpid, dst_ip) -> out_port
ROUTING_TABLE = {
    (1, '10.0.0.1'): 1,
    (1, '10.0.0.2'): 2,
    (1, '10.0.0.3'): 2,

    (2, '10.0.0.1'): 1,
    (2, '10.0.0.2'): 3,
    (2, '10.0.0.3'): 2,

    (3, '10.0.0.1'): 1,
    (3, '10.0.0.2'): 1,
    (3, '10.0.0.3'): 2,
}

class StaticRouting(object):
    def __init__(self):
        core.openflow.addListeners(self)

    def _handle_ConnectionUp(self, event):
        dpid = event.dpid
        log.info("=== Switch %s connected ===", dpidToStr(dpid))

        # Rule 1: Flood ALL ARP packets so hosts can resolve MACs
        msg = of.ofp_flow_mod()
        msg.priority = 20
        msg.match.dl_type = 0x0806        # ARP ethertype
        msg.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))
        event.connection.send(msg)
        log.info("  [ARP FLOOD RULE] Switch %s | ARP -> FLOOD", dpid)

        # Rule 2: Install static IPv4 routes
        for (switch_id, dst_ip), out_port in ROUTING_TABLE.items():
            if switch_id != dpid:
                continue
            msg = of.ofp_flow_mod()
            msg.priority = 10
            msg.match.dl_type = 0x0800    # IPv4 ethertype
            msg.match.nw_dst = dst_ip
            msg.actions.append(of.ofp_action_output(port=out_port))
            event.connection.send(msg)
            log.info("  [FLOW INSTALLED] Switch %s | dst=%s -> port %s",
                     dpid, dst_ip, out_port)

    def _handle_PacketIn(self, event):
        log.warning("[PACKET_IN] Unmatched packet on switch %s",
                    dpidToStr(event.dpid))

def launch():
    core.registerNew(StaticRouting)
