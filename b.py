from pyinfra.operations import files

files.put(
    src="b.txt",
    dest="/etc/motd",
)
