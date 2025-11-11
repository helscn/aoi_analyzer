@CALL ./.venv/Scripts/activate.bat

pyinstaller --onedir --noconsole --icon icon.ico --clean ^
 --exclude-module PySide6.QtBluetooth ^
 --exclude-module PySide6.QtMultimedia ^
 --exclude-module PySide6.QtNfc ^
 --exclude-module PySide6.QtNetwork ^
 --exclude-module PySide6.QtWebEngineCore ^
 --exclude-module PySide6.QtWebEngineWidgets ^
 --exclude-module PySide6.QtWebChannel ^
 --exclude-module PySide6.Qt3DAnimation ^
 --exclude-module PySide6.Qt3DRender ^
 --exclude-module PySide6.QtLocation ^
 --exclude-module PySide6.QtPositioning ^
 --exclude-module PySide6.QtSensors ^
 ShowPlot.py