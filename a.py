from pyinfra.operations import files

files.put(
    src="a.txt",
    dest="/etc/motd",
)
