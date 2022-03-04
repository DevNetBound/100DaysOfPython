How create batch folders with powershell:
First: Navigate to the directory where you want the folders to be batch created by using the 'cd' command.
The powershell command is below. '#' are comments.
```
md -Name $_ $(0..100 | % { "dir_name{0:000}" -f $_ } )
```
# 'md' is make directory
# 'dir_name' will be the beginning part of the name of the folders
# the folders will be 3 digits 001 002 -> 098 099 100
# 0..100 means the folders will be created as dir_name000 dir_name001 -> dir_name099 dir_name100
# {0:000} determines how many digits will be in the number
# {0:00} is 01 02 -> 99
# {0:0000} is 0001 0002 -> 0099 0100
# if you have {0:00} then the numbers will be 01 02 -> 99 then 100
# '100' is three digits only, the {0:00} forces leading zeros in single digit numbers
# and {0:0000} forces a leading zero in triple digit numbers
# Play around with the command above in powershell to make the command work for you.

