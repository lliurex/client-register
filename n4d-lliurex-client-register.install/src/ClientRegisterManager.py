#!/usr/bin/python3
import sys
import os
import threading
import subprocess
import copy
import time
import n4d.server.core as n4dcore
import n4d.responses
import xmlrpc.client as n4dclient
import ssl
import re

class ClientRegisterManager:
	
	def __init__(self):
		
		self.core=n4dcore.Core.get_core()
		self.current_cart=1
				
	#def init

	def get_current_cart(self):

		ret=self.core.get_variable("CONTROLLED_CLASSROOM")
		if ret["status"]==0:
			try:
				self.current_cart=int(ret["return"])
				ret["return"]=self.current_cart
			except:
				self.current_cart=ret["return"]

		return n4d.responses.build_successful_call_response(ret)

	#def get_current_cart

	def set_cart(self,new_cart):

		update_var=False
		msg_error=""
		result={"status":False,"msgError":""}
		previous_cart=self.current_cart

		try:
			tmpCart=int(new_cart)
			if tmpCart<=14:
				update_var=True
			else:
				msg_error="Cart value invalid"
		except Exception as e:
			msg_error=str(e)
			pass

		if update_var:
			ret=self.core.set_variable("CONTROLLED_CLASSROOM",int(new_cart))

			if ret.get("status")==0:
				cmd="natfree-tie update"
				p=subprocess.Popen(cmd,shell=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
				pout,perror=p.communicate()
				return_code=p.returncode
				if return_code==0:
					cmd="systemctl stop pre-sync-on-server-ready"
					os.system(cmd)
					cmd="systemctl start pre-sync-on-server-ready"
					os.system(cmd)
					result={"status":True,"msgError":ret}
				else:
					self.core.set_variable("CONTROLLED_CLASSROOM",previous_cart)
					result={"status":False,"msgError":perror.decode()}
			else:
				result={"status":False,"msgError":ret}
		else:
			result={"status":False,"msgError":msg_error}
			
		return n4d.responses.build_successful_call_response(result)

	#def set_cart
		
#class ClientRegisterManager
