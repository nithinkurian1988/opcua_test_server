from opcua import ua, Server
import time, random

server = Server()
server.set_endpoint("opc.tcp://127.0.0.1:4849")

#create a new address space
address_space = server.register_namespace("MyOPCServer")

#create a folder to organize nodes
folder = server.get_objects_node().add_folder(address_space, "Machines")

#Create an object to represent a machine
machine = folder.add_object(address_space, "Machine1")

# Create a temperature variable
temperature = machine.add_variable(address_space, "Temperature1", 30.0)
# make the variable writable by clients
temperature.set_writable()

# Create a pressure variable
pressure = machine.add_variable(address_space, "Pressure1", 1.0)
# make the variable writable by clients
pressure.set_writable()

