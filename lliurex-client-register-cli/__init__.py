#!/usr/bin/env python3

import os
import subprocess
import n4d.client
import sys
import syslog
import pwd
import grp
import getpass
import signal
import codecs

signal.signal(signal.SIGINT,signal.SIG_IGN)

class ClientRegisterCliManager(object):

	def __init__(self,mode):
		
		self.currentUser=""
		self.unattendedMode=mode
		self.currentCart=1
		self.n4dClient=n4d.client.Client()
		self._getCurrentUser()

	#def __init__

	def createClient(self):

		if self.currentUser!="":
			password=getpass.getpass('   [Client-Register]: Enter your password:')
			client=n4d.client.Client("https://localhost:9779",self.currentUser,password)
			
			try:
				ticket=client.get_ticket()
				self.n4dClient=n4d.client.Client(ticket=ticket,timeout=60)
			except Exception as e:
				msg="Authentication failed. Unable to execute action"
				self._writeLog(msg)
				print(f'   [Client-Register]: {msg}')
				sys.exit(1)
		else:
			masterKey=n4d.client.Key.master_key()
			
			if masterKey.valid():
				self.n4dClient=n4d.client.Client(key=masterKey,timeout=60)
			else:
				print('   [Client-Register]: You need root privilege to run this tool')

	#def createClient

	def showCurrentConfig(self):

		ret=self._getInfo("Initial")

		if ret==0:
			if self.currentCart!="":
				print(f'   [Client-Register]: Current cart assigned to laptop: {self.currentCart}')
			else:
				print('   [Client-Register]: NO cart assigned to laptop')
			return 0
		else:
			print('   [Client-Register]: Error loading configuration')
			return 1

	#def showCurrentConfig

	def setCart(self,cart):

		ret=self._getInfo("Initial")
		self._writeLog(f'Changes in client register. Changed cart to: {cart}')

		if ret!=0:
			print('   [Client-Register]: Unable to get config')
			return 1

		maxNumCart=self._getMaxCart()

		if int(cart)>maxNumCart:
			print('   [Client-Register]: The cart to be assigned is not valid')
			self._writeLog(f'Changes Abort: Cart value is not valid: {cart}')
			return 1

		if int(cart)==int(self.currentCart):
			print('   [Client-Register]: The indicated cart already assigned. Nothing to do')
			self._writeLog('Changes in client-register. Nothing to do')
			return 0

		if not self.unattendedMode:
			response=input('   [Client-Register]: Do you want to change the cart assigned to the laptop? (yes/no)): ').lower()
		else:
			response='yes'

		if not response.startswith('y'):
			print('   [Client-Register]: Action canceled')
			self._writeLog('Changes in client-register. Aborted')
			return 0

		self.createClient()
		try:
			ret=self.n4dClient.ClientRegisterManager.set_cart(int(cart))
			if ret.get("status"):
				msg="Changes in client-register. Result successfull"
				print(f'   [Client-Register]: {msg}')
				self._writeLog(msg)
				ret=self._getInfo('End')
				return 0
			else:
				print('   [Client-Register]: Unable to change the cart')
				self._writeLog(f'Changes in client-register. Error: {ret.get("msgError")}')
				return 1

		except Exception as e:
			print('   [Client-Register]: Unable to change the cart')
			self._writeLog(f'Changes in client-register. Error: {e}')
			return 1
	
	#def setCart

	def _getInfo(self,step="Initial"):

		try:
			self._writeLog('Client-Register. {step} configuration:')
			ret=self.n4dClient.ClientRegisterManager.get_current_cart()
			if ret.get('status')==0:
				self.currentCart=ret.get("return")
				self._writeLog('- Current cart assigned: {self.currentCart}')
				return 0
			else:
				self._writeLog('- Error loading configuration: {ret}')
				return 1
		except Exception as e:
			self._writeLog('- Error loading configuration: {e}')
			return 1

	#def _getInfo

	def _getMaxCart(self):

		cmd="nfctl get NF_DEF_IP_NUMBER"
		p=subprocess.Popen(cmd,shell=True,stdout=subprocess.PIPE)
		pout=p.communicate()[0].decode().strip()
		
		return int(pout)-1

	#def _getMaxCart

	def _getCurrentUser(self):

		sudoUser=os.environ.get("SUDO_USER","")
		loginUser=""
		pkexecUser=""

		try:
			loginUser=os.getlogin()
		except:
			pass

		pkexec_uid=os.environ.get("PKEXEC_UID")
		if pkexec_uid:
			try:
				pkexecUser=subprocess.check_output(["id", "-un", pkexec_uid]).decode().strip()
			except:
				pass

		if pkexecUser and pkexecUser !="root":
			self.currentUser=pkexecUser

		elif sudoUser and sudoUser!="root":
			self.currentUser=sudoUser
			
		else:
			self.currentUser=loginUser

		self._writeLog("Init session in lliurex-client-register CLI")
		
		if loginUser:
			self._writeLog(f"User login in CLI: {self.currentUser}")
		else:
			self._writeLog("User login in CLI: No current user detected. A script may have been executed at login")

		if self.unattendedMode:
			self.currentUser=""
			
		self._writeLog(f"Unattended Mode:{self.unattendedMode}")

	#def _getCurrentUser

	def _writeLog(self,msg):

		syslog.openlog("CLIENT-REGISTER")
		syslog.syslog(msg)

	#def writeLog

#class ClientRegisterCliManager	



