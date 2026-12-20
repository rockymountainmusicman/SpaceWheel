; Inno Setup script, built by the CI workflow (see .github/workflows/build.yml)
[Setup]
AppId={{0468A639-5122-4479-AA5A-333F81A2EAB7}
AppName=SpaceWheel
AppVersion=0.1.0
AppPublisher=uFx
DefaultDirName={autopf}\SpaceWheel
DisableProgramGroupPage=yes
SourceDir=..
OutputDir=installer\Output
OutputBaseFilename=SpaceWheel-Setup
Compression=lzma2
SolidCompression=yes
ArchitecturesAllowed=x64
ArchitecturesInstallIn64BitMode=x64
PrivilegesRequired=admin

[Types]
Name: "full"; Description: "Full installation"
Name: "custom"; Description: "Custom installation"; Flags: iscustom

[Components]
Name: "vst3"; Description: "VST3 plugin"; Types: full custom; Flags: fixed
Name: "standalone"; Description: "Standalone application"; Types: full

[Files]
Source: "dist\VST3\SpaceWheel.vst3\*"; DestDir: "{commoncf64}\VST3\SpaceWheel.vst3"; Flags: recursesubdirs createallsubdirs ignoreversion; Components: vst3
Source: "dist\Standalone\SpaceWheel.exe"; DestDir: "{app}"; Flags: ignoreversion skipifsourcedoesntexist; Components: standalone

[Icons]
Name: "{autoprograms}\SpaceWheel"; Filename: "{app}\SpaceWheel.exe"; Components: standalone
