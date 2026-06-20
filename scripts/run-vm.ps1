qemu-system-x86_64 -m 512M -hda vm_jeu.qcow2 -netdev "user,id=net0,hostfwd=tcp:127.0.0.1:2222-:22" -device "e1000,netdev=net0" -machine "pc,accel=tcg" -cpu qemu64 -smp 1
