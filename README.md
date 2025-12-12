# homework-lab6
My homework for teamwork.

task of lab6:

Develop a class for file handling. The class must contain basic methods such as reading and writing to a file, as well as the ability to append to a file (preserving the previous content).

The file path and name must be passed through the class constructor. When creating an instance of the class, it is necessary to check if the file exists. If the file does not exist, an appropriate exception must be raised. During reading or writing, if the file is corrupted or writing is impossible, an appropriate exception must be raised.

Custom exceptions must be implemented:

FileNotFound: File not found.

FileCorrupted: File is damaged (issues with access or reading the file itself).

Additionally, develop a decorator to log write, read, and creation operations. Implement a parameterized decorator logged that accepts an exception class and a mode as arguments. The mode can be "console" or "file".

When an exception occurs in a decorated method, it is logged using the logging module. In console mode, logging occurs in the console; in file mode, logs are written to a file. The log file type is text.File for read/write is json.