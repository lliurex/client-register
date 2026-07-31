#!/usr/bin/python3

from PySide6.QtCore import QObject,Signal,Slot,QThread,Property,QTimer,Qt,QModelIndex,QUrl
from PySide6.QtGui import QDesktopServices
import os
import signal
import copy
import time
import N4dManager

signal.signal(signal.SIGINT, signal.SIG_DFL)

class GatherInfo(QThread):

	infoGathered=Signal(bool)

	def __init__(self,manager):

		super().__init__()
		self.manager=manager
	
	#def __init__
		
	def run(self,*args):
		
		ret=self.manager.loadConfig()
		self.infoGathered.emit(ret)

	#def run

#class GatherInfo

class UpdateInfo(QThread):

	infoUpdated=Signal(dict)

	def __init__(self,manager,info):

		super().__init__()

		self.manager=manager
		self.updateInfo=info
	
	#def __init__

	def run(self,*args):
		
		ret=self.manager.applyChanges(self.updateInfo)
		self.infoUpdated.emit(ret)
	
	#def run

#class UpdateInfo

class LliurexClientRegister(QObject):

	SAVE_DATA_MSG=30
	RESTORE_DATA_MSG=31

	currentStackChanged=Signal()
	currentOptionsStackChanged=Signal()
	showSpinnerChanged=Signal()
	currentClientCartChanged=Signal()
	maxNumCartChanged=Signal()
	hasSettingsChangesChanged=Signal()
	showSettingsMessageChanged=Signal()
	showChangesDialogChanged=Signal()
	showPopUpChanged=Signal()
	closeGuiChanged=Signal()

	def __init__(self,ticket=None):

		super().__init__()
		self.n4dMan=N4dManager.N4dManager()
		self.initBridge(ticket)

	#def __init__

	@Property(int,notify=currentStackChanged)
	def currentStack(self):

		return self._currentStack

	#def currentStack

	@currentStack.setter
	def currentStack(self,currentStack):

		if self._currentStack!=currentStack:
			self._currentStack=currentStack
			self.currentStackChanged.emit()

	#def currentStack

	@Property(int,notify=currentOptionsStackChanged)
	def currentOptionsStack(self):

		return self._currentOptionsStack

	#def currentOptionsStack

	@currentOptionsStack.setter
	def currentOptionsStack(self,currentOptionsStack):

		if self._currentOptionsStack!=currentOptionsStack:
			self._currentOptionsStack=currentOptionsStack
			self.currentOptionsStackChanged.emit()

	#def currentOptionsStack

	@Property(bool,notify=showSpinnerChanged)
	def showSpinner(self):

		return self._showSpinner

	#def showSpinner

	@showSpinner.setter
	def showSpinner(self,showSpinner):

		if self._showSpinner!=showSpinner:
			self._showSpinner=showSpinner
			self.showSpinnerChanged.emit()

	#def showSpinner

	@Property(int,notify=currentClientCartChanged)
	def currentClientCart(self):

		return self._currentClientCart

	#def currentClientCart

	@currentClientCart.setter
	def currentClientCart(self,currentClientCart):

		if self._currentClientCart!=currentClientCart:
			self._currentClientCart=currentClientCart
			self.currentClientCartChanged.emit()

	#def currentClientCart

	@Property(int,notify=maxNumCartChanged)
	def maxNumCart(self):

		return self._maxNumCart

	#def maxNumCart

	@maxNumCart.setter
	def maxNumCart(self,maxNumCart):

		if self._maxNumCart!=maxNumCart:
			self._maxNumCart=maxNumCart
			self.maxNumCartChanged.emit()

	#def maxNumCart

	@Property(bool,notify=hasSettingsChangesChanged)
	def hasSettingsChanges(self):

		return self._hasSettingsChanges

	#def hasSettingsChanges

	@hasSettingsChanges.setter
	def hasSettingsChanges(self,hasSettingsChanges):

		if self._hasSettingsChanges!=hasSettingsChanges:
			self._hasSettingsChanges=hasSettingsChanges
			self.hasSettingsChangesChanged.emit()

	#def hasSettingsChanges

	@Property(dict,notify=showSettingsMessageChanged)
	def showSettingsMessage(self):

		return self._showSettingsMessage

	#def showSettingsMessage

	@showSettingsMessage.setter
	def showSettingsMessage(self,showSettingsMessage):

		if self._showSettingsMessage!=showSettingsMessage:
			self._showSettingsMessage=showSettingsMessage
			self.showSettingsMessageChanged.emit()

	#def showSettingsMessage

	@Property(bool,notify=showChangesDialogChanged)
	def showChangesDialog(self):

		return self._showChangesDialog

	#def _showChangesDialog

	@showChangesDialog.setter
	def showChangesDialog(self,showChangesDialog):

		if self._showChangesDialog!=showChangesDialog:
			self._showChangesDialog=showChangesDialog
			self.showChangesDialogChanged.emit()

	#def showChangesDialog

	@Property(dict,notify=showPopUpChanged)
	def showPopUp(self):

		return self._showPopUp

	#def showPopUp	

	@showPopUp.setter
	def showPopUp(self,showPopUp):
		
		if self._showPopUp!=showPopUp:
			self._showPopUp=showPopUp		
			self.showPopUpChanged.emit()

	#def showPopUp

	@Property(bool,notify=closeGuiChanged)
	def closeGui(self):

		return self._closeGui

	#def closeGui	

	@closeGui.setter
	def closeGui(self,closeGui):
		
		if self._closeGui!=closeGui:
			self._closeGui=closeGui		
			self.closeGuiChanged.emit()

	#def closeGui

	def initBridge(self,ticket):

		self._hasSettingsChanges=False
		self._showSettingsMessage={"show":False,"msgCode":"","type":""}
		self._showChangesDialog=False
		self._closeGui=False
		self._showPopUp={"show":False,"msgCode":""}
		self._currentStack=0
		self._currentOptionsStack=0
		self._currentClientCart=self.n4dMan.currentClientCart
		self._maxNumCart=self.n4dMan.maxNumCart
		self._showSpinner=True
		self.changeInRegistration=False
		self.n4dMan.setServer(ticket)
		self.gatherInfoT=GatherInfo(self.n4dMan)
		self.gatherInfoT.start()
		self.gatherInfoT.infoGathered.connect(self._loadConfig)
		self.gatherInfoT.finished.connect(self.gatherInfoT.deleteLater)

	#def initBridge

	@Slot(bool)
	def _loadConfig(self,ret):		

		if not ret or self._maxNumCart==0:
			if self.currentStack==0:
				self.showSpinner=False
			else:
				self.showSettingsMessage={"show":True,"msgCode":self.n4dMan.ERROR_LOADING_CONFIGURATION,"type":self.n4dMan.KIRIGAMI_MSG_ERROR}

			return 
		
		self._loadVars()

	#def _loadConfig

	def _loadVars(self):

		self.currentClientCart=self.n4dMan.currentClientCart
		self.currentStack=1
			
	#def _loadVars

	@Slot(int)
	def updateCart(self,value):

		self.showSettingsMessage={"show":False,"msgCode":"","type":""}

		if value!=self.currentClientCart:
			self.currentClientCart=int(value)
		
		self.hasSettingsChanges=(self.currentClientCart!=self.n4dMan.currentClientCart)

	#def manageRegisterOptions
	
	@Slot()
	def applyChanges(self):

		self.showSettingsMessage={"show":False,"msgCode":"","type":""}
		self.showPopUp={"show":True,"msgCode":LliurexClientRegister.SAVE_DATA_MSG}
		self.showChangesDialog=False
		self.updateInfoT=UpdateInfo(self.n4dMan,self.currentClientCart+1)
		self.updateInfoT.start()
		self.updateInfoT.infoUpdated.connect(self._updateInfoRet)
		self.updateInfoT.finished.connect(self.updateInfoT.deleteLater)

	#def applyChanges	

	@Slot(dict)
	def _updateInfoRet(self,ret):

		if ret.get("status"):
			self._initForm()
			self.closeGui=True
		else:
			self.closeGui=False

		self.showPopUp={"show":False,"msgCode":""}
		self.showSettingsMessage={"show":True,"msgCode":ret.get("code"),"type":ret.get("type")}

	#def _updateInfoRet

	@Slot()
	def cancelChanges(self):

		self.showPopUp={"show":True,"msgCode":LliurexClientRegister.RESTORE_DATA_MSG}
		self.showChangesDialog=False
		self.showSettingsMessage={"show":False,"msgCode":"","type":""}
		self._initForm()

	#def cancelChanges

	def _initForm(self):

		self._loadVars()
		self.changeInRegistration=False
		self.hasSettingsChanges=False
		self.showPopUp={"show":False,"msgCode":""}
		self.closeGui=True

	#def _initForm

	@Slot(str)
	def manageChangesDialog(self,action):
		
		if action=="Accept":
			self.applyChanges()
		elif action=="Discard":
			self.cancelChanges()
		elif action=="Cancel":
			self.closeGui=False
			self.showChangesDialog=False

	#def manageChangesDialog

	@Slot(int)
	def manageTransitions(self,stack):

		if self.currentOptionsStack!=stack:
			self.currentOptionsStack=stack

	#def manageTransitions
	
	@Slot()
	def openHelp(self):
		
		helpUrl='https://wiki.edu.gva.es/lliurex/tiki-index.php?page=Configuración-de-los-equipos-del-aula-móvil'
		QDesktopServices.openUrl(QUrl(helpUrl))

	#def openHelp

	@Slot()
	def closeApplication(self):

		self.closeGui=False
		if self.hasSettingsChanges:
			self.showChangesDialog=True
		else:
			self.closeGui=True

	#def closeApplication
	
#class LliurexClientRegister
