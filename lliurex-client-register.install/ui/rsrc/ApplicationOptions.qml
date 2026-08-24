import QtQuick 2.15
import QtQuick.Controls 2.15
import QtQuick.Layouts 1.15


RowLayout{
    id: optionsGrid
    spacing:10

    Rectangle{
        width:160
        Layout.fillHeight:true
        border.color: palette.mid

        ColumnLayout{
            id: menuGrid
            Layout.fillWidth:true
            Layout.fillHeight: true
            spacing: 0

            MenuOptionBtn {
                id:wifiItem
                optionText:i18nd("lliurex-client-register","Configuration")
                optionIcon:"actions/24/configure.svg"
                optionEnabled:true
                onMenuOptionClicked:clientRegisterBridge.manageTransitions(0)
            }

            MenuOptionBtn {
                id:helpItem
                optionText:i18nd("lliurex-client-register","Help")
                optionIcon:"actions/24/help-contents.svg"
                onMenuOptionClicked:clientRegisterBridge.openHelp();
            }
        }
    }

    ColumnLayout{
        Layout.fillWidth:true
        Layout.fillHeight:true
        spacing:0

        StackView{
            id: optionsView
            Layout.fillWidth:true
            Layout.fillHeight: true

            property int currentIndex:clientRegisterBridge.currentOptionsStack   
            initialItem:settingsView

            onCurrentIndexChanged:{
                switch (currentIndex){
                    case 0:
                        optionsView.replace(settingsView)
                        break;
                 }
            }

            replaceEnter: Transition {
                NumberAnimation {
                    property: "opacity"
                    from: 0
                    to: 1
                    duration: 60
                }
            }

            replaceExit: Transition {
                NumberAnimation {
                    property: "opacity"
                    from: 1
                    to: 0
                    duration: 60
                }
            }

            Component{
                id:settingsView
                Settings{
                    id:settings
                }
            }
        }

    }

    CustomPopup{
        id:synchronizePopup
    }
}

