import os
import sys
import psutil
from PyQt5 import uic, QtCore, QtWidgets


# root class
class MyColorPickerWindow(QtWidgets.QMainWindow):
    def __init__(self, parent=None):
        super(MyColorPickerWindow, self).__init__(parent)
        uic.loadUi('ui.ui', self)
        self.setWindowFlags(QtCore.Qt.FramelessWindowHint)
        self.setAttribute(QtCore.Qt.WA_TranslucentBackground)
        self.main_frame.setGraphicsEffect(QtWidgets.QGraphicsDropShadowEffect(blurRadius=10, xOffset=0, yOffset=0))
        self.show(); self.Center()

        # set the button action
        self.pb_close.clicked.connect(self.CloseWindow)
        self.pb_minimize.clicked.connect(self.MinimizeWindow)
        self.lb_picker.mousePressEvent = self.SetColor

        # set the widgets tool tips
        self.pb_close.setToolTip('Close')
        self.pb_minimize.setToolTip('Minimize')
        self.lb_picker.setToolTip('Get and set color code')
        
        self.tb_rgb_code.setToolTip('Show the RGB code from color picker')
        self.tb_hex_code.setToolTip('Show the Hex code from color picker')
        
        
    # set mouse press event
    def mousePressEvent(self, event):
        self.oldPosition = event.globalPos()

    # set mouse move event
    def mouseMoveEvent(self, event):
        try:
            delta = QtCore.QPoint(event.globalPos() - self.oldPosition)
            self.move(self.x() + delta.x(), self.y() + delta.y())
            self.oldPosition = event.globalPos()
        except: QtCore.QPoint(event.globalPos())
        
    # get and set color
    def SetColor(self, mouseEvent):
        try:
            rgb, hex = self.ColorPicker()
            self.tb_rgb_code.setText(rgb)
            self.tb_hex_code.setText(hex)
            self.main_frame.setStyleSheet('background-color: '+ rgb +'; border-radius: 5px;')
        except: pass
        
    # get rgb and hex color code
    def ColorPicker(self):
        self.color = QtWidgets.QColorDialog.getColor()
        if self.color.isValid():
            r, g, b, _ = self.color.getRgb()
            return (f'rgb({r}, {g}, {b})', self.color.name())
    
    # minimize windows
    def MinimizeWindow(self):
        self.showMinimized()
        
    # close the window
    def CloseWindow(self):
        self.close()
        myID = os.getpid()
        for proc in psutil.process_iter():
            try:
                if proc.pid == myID:
                    proc.kill()
            except: pass
        
    # set the window in center position
    def Center(self):
        qr = self.frameGeometry()
        cp = QtWidgets.QDesktopWidget().availableGeometry().center()
        qr.moveCenter(cp)
        self.move(qr.topLeft())

# root
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    main_win = MyColorPickerWindow()
    sys.exit(app.exec_())