; 深牢余烬 Windows 安装包（Inno Setup 7）
; 编译：& "C:\Program Files\Inno Setup 7\ISCC.exe" 安装包_深牢余烬.iss
; 产物：发布\深牢余烬-0.1.4-setup.exe
; 安装包图标与桌面 / 开始菜单快捷方式图标都用 素材\自绘\图标.ico（0.1.4 新图标）。

#define MyAppName "深牢余烬"
#define MyAppVersion "0.1.4"
#define MyAppPublisher "陈柏林"
#define MyAppURL "https://github.com/benxiaoniao/abyss-dungeon"

[Setup]
AppId={{6C1E4A52-9D3B-4F87-B0E1-7A2D5C9E1F04}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppVerName={#MyAppName} {#MyAppVersion}
AppPublisher={#MyAppPublisher}
AppPublisherURL={#MyAppURL}
AppSupportURL={#MyAppURL}
AppUpdatesURL={#MyAppURL}/releases
VersionInfoVersion=0.1.4.0
VersionInfoCompany={#MyAppPublisher}
VersionInfoDescription=深牢余烬 · 回合制肉鸽
VersionInfoProductName={#MyAppName}
VersionInfoProductVersion={#MyAppVersion}
DefaultDirName={autopf}\深牢余烬
DefaultGroupName=深牢余烬
DisableProgramGroupPage=yes
DisableWelcomePage=no
AllowNoIcons=yes
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog
OutputDir=发布
OutputBaseFilename=深牢余烬-0.1.4-setup
SetupIconFile=素材\自绘\图标.ico
UninstallDisplayIcon={app}\素材\自绘\图标.ico
UninstallDisplayName={#MyAppName}
WizardImageFile=素材\自绘\安装图_大.bmp
WizardSmallImageFile=素材\自绘\安装图_小.bmp
WizardStyle=modern
Compression=lzma2/max
SolidCompression=yes
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
SetupLogging=yes

[Languages]
Name: "chinesesimplified"; MessagesFile: "compiler:Languages\ChineseSimplified.isl"

[Tasks]
Name: "desktopicon"; Description: "创建桌面快捷方式"; GroupDescription: "附加任务："; Flags: checkedonce

[Files]
Source: "发布\深牢余烬\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{autoprograms}\深牢余烬"; Filename: "{app}\启动游戏.bat"; WorkingDir: "{app}"; IconFilename: "{app}\素材\自绘\图标.ico"; IconIndex: 0; Comment: "深牢余烬 · 回合制肉鸽"
Name: "{autodesktop}\深牢余烬"; Filename: "{app}\启动游戏.bat"; WorkingDir: "{app}"; IconFilename: "{app}\素材\自绘\图标.ico"; IconIndex: 0; Comment: "深牢余烬 · 回合制肉鸽"; Tasks: desktopicon

[Run]
Filename: "{app}\启动游戏.bat"; Description: "现在启动 {#MyAppName}"; Flags: nowait postinstall skipifsilent shellexec