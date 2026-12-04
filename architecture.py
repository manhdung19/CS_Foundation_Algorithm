
import struct
import platform
import sys

print("Machine:", platform.machine())

print("Python architecture:",
      struct.calcsize("P") * 8, "bit")

print("Pointer size:",
      struct.calcsize("P"), "bytes")

print("Integer object size:",
      sys.getsizeof(10), "bytes")

print("Max Py_ssize_t:",
      sys.maxsize)

print("32-bit combinations:", 2**32)
print("64-bit combinations:", 2**64)
