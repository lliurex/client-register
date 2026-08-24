import QtQuick 2.15
import QtQuick.Controls 2.15
import QtQuick.Layouts 1.15
import QtQuick.Dialogs 1.3
import org.kde.plasma.core 2.1 as PlasmaCore
import org.kde.kirigami 2.16 as Kirigami

Rectangle{
    color:"transparent"

    ColumnLayout{
        id:generalLayout
        anchors.top:parent.top
        anchors.left:parent.left
        anchors.right:parent.right
        anchors.bottom:btnBox.top

        anchors.leftMargin:5
        anchors.rightMargin:15
        anchors.bottomMargin:25
        spacing: 10

        Text{ 
            text:i18nd("lliurex-client-register","Laptop cart configuration")
            font.pointSize: 16
        }

        Kirigami.InlineMessage {
            id: messageLabel
            visible:clientRegisterBridge.showSettingsMessage.show
            text:getMessageText(clientRegisterBridge.showSettingsMessage.msgCode)
            type:getMessageType(clientRegisterBridge.showSettingsMessage.type)
            Layout.fillWidth:true
        }

        RowLayout{
            id: optionsGrid
            spacing:5

            Text{
                id:registrationText
                text:i18nd("lliurex-client-register","Laptop assigned to the cart:")
                font.pointSize:10
                Layout.alignment:Qt.AlignVCenter
            }

            ComboBox{
                id:cartsValues
                Layout.preferredWidth:80
                currentIndex:clientRegisterBridge.currentClientCart
                model:clientRegisterBridge.maxNumCart
                delegate:ItemDelegate{
                    width:40
                    text:index+1
                }
                displayText:currentIndex+1
                Layout.alignment:Qt.AlignVCenter
                onActivated:{
                    clientRegisterBridge.updateCart(cartsValues.currentIndex)
                }
            }
        }


        Item{
            Layout.fillHeight:true
        }
    }


    RowLayout{
        id:btnBox
        anchors.bottom: parent.bottom
        anchors.right:parent.right
        anchors.margins:15
        spacing:10

        Button {
            id:applyBtn
            visible:true
            focus:true
            display:AbstractButton.TextBesideIcon
            icon.name:"dialog-ok"
            text:i18nd("lliurex-client-register","Apply")
            enabled:clientRegisterBridge.hasSettingsChanges?true:false 
            Keys.onReturnPressed: applyBtn.clicked()
            Keys.onEnterPressed: applyBtn.clicked()
            onClicked:{
                closeTimer.stop()
                clientRegisterBridge.applyChanges()
                
            }
        }
        Button {
            id:cancelBtn
            visible:true
            focus:true
            display:AbstractButton.TextBesideIcon
            icon.name:"dialog-cancel"
            text:i18nd("lliurex-client-register","Cancel")
            enabled:clientRegisterBridge.hasSettingsChanges?true:false 
            Keys.onReturnPressed: cancelBtn.clicked()
            Keys.onEnterPressed: cancelBtn.clicked()
            onClicked:{
                closeTimer.stop()
                clientRegisterBridge.cancelChanges()
            }
        }
    } 

    ChangesDialog{
        id:settingsChangesDialog
        dialogVisible:clientRegisterBridge.showChangesDialog
        dialogTitle:"Lliurex Client Register"+" - "+i18nd("lliurex-client-register","Cart configuration")
        dialogMsg:i18nd("lliurex-client-register","The are pending changes to apply.\nDo you want apply the changes or discard them?")
        btnDiscardText:i18nd("lliurex-client-register","Discard")
        btnDiscardIcon:"delete"
        btnCancelText:i18nd("lliurex-client-register","Cancel")
        btnCancelIcon:"dialog-cancel"

        Connections{
            target:settingsChangesDialog
            function onDialogApplyClicked(){
                clientRegisterBridge.manageChangesDialog("Accept")
            }
            function onDiscardDialogClicked(){
                clientRegisterBridge.manageChangesDialog("Discard")
            }
            function onRejectDialogClicked(){
                clientRegisterBridge.manageChangesDialog("Cancel")
            }

        }
    }

    function getMessageText(code){

        switch (code){
            case 10:
                return i18nd("lliurex-client-register","Changes applied successfully")
            case -10:
                return i18nd("lliurex-client-register","Error assigning laptop to cart")
            default:
                return ""
        }
    }

    function getMessageType(type){

        switch (type) {
            case 0:
                return Kirigami.MessageType.Positive
            case 1:
                return Kirigami.MessageType.Error
            case 2:
                return Kirigami.MessageType.Warning
            case 3:
                return Kirigami.MessageType.Information
           default:
                return Kirigami.MessageType.Information
        }

    } 
} 
