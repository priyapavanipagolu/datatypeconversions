Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#datatype conversions
#int
int(6)
6
int(8.9)
8
int("pavani")
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int("pavani")
ValueError: invalid literal for int() with base 10: 'pavani'
>>> int(8+9j)
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    int(8+9j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
>>> int(True)
1
>>> #float
>>> float(9)
9.0
>>> float(8.9)
8.9
>>> float("pavani)
...       
SyntaxError: unterminated string literal (detected at line 1)
>>> float("pavani")
...       
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    float("pavani")
ValueError: could not convert string to float: 'pavani'
>>> float("8+9j")
...       
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    float("8+9j")
ValueError: could not convert string to float: '8+9j'
>>> float(True)
...       
1.0
>>> #str
...       
>>> str(9)
...       
'9'
>>> str(9.9)
...       
'9.9'
>>> str("pavani")
...       
'pavani'
>>> str(9+2j)
      
'(9+2j)'
str(True)
      
'True'
#complex
      
complex(6)
      
(6+0j)
complex(9+8j)
      
(9+8j)
complex("string")
      
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    complex("string")
ValueError: complex() arg is a malformed string
complex(True)
      
(1+0j)
#boolean
      
bool(8)
      
True
bool(9.8)
      
True
bool("pavani")
      
True
bool(8+9j)
      
True
bool(False)
      
False
