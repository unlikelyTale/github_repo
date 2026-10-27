#!/bin/bash
# var='AD'
# echo $var

#read user input
# echo "Enter names :"
# read name1 name2 name3
# echo "Entered names are $name1,$name2,$name3"

read -p 'Enter Username :' user_var
read -sp 'Enter Password :' pass_var
echo
echo "Username is $user_var"
echo "Password is $pass_var"