import configparser

config = configparser.ConfigParser()
# print(type(config))
res = config.read('/Users/AN20379044/Desktop/Python_Test_Files/python_files/config.conf')

dev_config = dict(config.items('DEV'))
print(dev_config.get('spark.app.name'))


