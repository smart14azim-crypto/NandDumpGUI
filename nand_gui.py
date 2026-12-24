name: Build NAND Dump GUI (x32)

on:
  push:
    branches: [ main, master ]
  workflow_dispatch: # Позволяет запускать сборку вручную кнопкой

jobs:
  build-windows-x32:
    runs-on: windows-latest

    steps:
    - name: Скачивание кода из репозитория
      uses: actions/checkout@v4

    - name: Установка 32-битного Python (x86)
      uses: actions/setup-python@v5
      with:
        python-version: '3.11'
        architecture: 'x86' # Ключевой параметр для сборки под x32!

    - name: Установка PyInstaller
      run: |
        python -m pip install --upgrade pip
        pip install pyinstaller

    - name: Сборка 32-битного EXE
      run: |
        pyinstaller --onefile --noconsole --name "NandDumpGUI_x32" nand_gui.py

    - name: Загрузка готового EXE в артефакты
      uses: actions/upload-artifact@v4
      with:
        name: NandDumpGUI-x32-Windows
        path: dist/NandDumpGUI_x32.exe
