from game.command_router import CommandRouter
from vm.vm_controller import VMController

vm = CommandRouter(VMController())
vm.router("sudo systemctl start vpn")
vm.router("sudo systemctl status vpn")
vm.router("sudo systemctl stop vpn")
vm.router("ip a")
vm.vm.deconnecter()