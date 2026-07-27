#!/usr/bin/python3

import n4d.client
import os
import subprocess
import sys
import syslog
import json
import codecs
import pwd
import grp

class N4dManager:

	APPLY_CHANGES_SUCCESSFUL=10
	CHANGE_REGISTRATION_ERROR=-10

	KIRIGAMI_MSG_OK=0
	KIRIGAMI_MSG_ERROR=1
	KIRIGAMI_MSG_WARNING=2
	KIRIGAMI_MSG_INFO=3

	def __init__(self):

		self.debug=False
		self.currentClientCart=1
		self.maxNumCart=0
		self._getCartsValues()
	
	#def __init__

	def setServer(self,ticket):
		
		ticket=ticket.replace('##U+0020##',' ')
		self.currentUser=ticket.split(' ')[2]
		tk=n4d.client.Ticket(ticket)
		self.client=n4d.client.Client(ticket=tk,timeout=60)

		self.writeLog("Init session in lliurex-client-register GUI")
		self.writeLog(f"User login in GUI: {self.currentUser}")

	#def setServer

	def _getCartsValues(self):

		cmd="nfctl get NF_DEF_IP_NUMBER"
		p=subprocess.Popen(cmd,shell=True,stdout=subprocess.PIPE)
		pout=p.communicate()[0].decode().strip()
		if pout!='':
			self.maxNumCart=int(pout)-1
		self.writeLog(f"- Maximum num of cars: {self.maxNumCart}")

	
	#def _getCartsValues

	def loadConfig(self,step="Initial"):

		try:
			self.writeLog(f"Client-Register. {step} configuration:")
			ret=self.client.ClientRegisterManager.get_current_cart()

			if not isinstance(ret,dict) or ret.get('status')!=0:
				self.writeLog(f"- Error loading configuration: {ret}")
				return False
	
			cartValue=ret.get('return')

			if cartValue in (None,""):
				self.currentClientCart=1
			else:
				self.currentClientCart=int(cartValue)-1

			self.writeLog(f"- Current cart assigned: {self.currentClientCart}")
			return True

		except Exception as e:
			self.writeLog(f"- Error loading configuration: {e}")
			return False

	#def loadConfig

	def applyChanges(self,cart):

		logPrefix="Changes in client-register"

		try:
			self.writeLog(f"{logPrefix}. Changed cart to: {cart}")
			ret=self.client.ClientRegisterManager.set_cart(cart)
			if ret.get("status"):
				result={"status":True,"code":N4dManager.APPLY_CHANGES_SUCCESSFUL,"type":N4dManager.KIRIGAMI_MSG_OK}
				self.writeLog(f"{logPrefix}. Result successfull")
				self.loadConfig('End')
			else:
				self.writeLog(f"{logPrefix}. Error: {ret.get("msg")}")
				result={"status":False,"code":N4dManager.CHANGE_REGISTRATION_ERROR,"type":N4dManager.KIRIGAMI_MSG_ERROR}
		except Exception as e:
			self.writeLog(f"{logPrefix}. Error: {e}")
			result={"status":False,"code":N4dManager.CHANGE_REGISTRATION_ERROR,"type":N4dManager.KIRIGAMI_MSG_ERROR}
 
		return result

	#def applyChanges

	def writeLog(self,msg):

		syslog.openlog("CLIENT-REGISTER")
		syslog.syslog(msg)

	#def writeLog
		
#class N4dManager
