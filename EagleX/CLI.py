from .ANSI_COLORS import ANSI; C = ANSI()
from .MODULES import IMPORT; M = IMPORT()

from ApkPatcher.Utils.Files_Check import __version__


Tag = f"\n{C.CC}————|———————|————{C.G}•❀ {C.OG}Tag {C.G}❀•{C.CC}————|———————|————\n"

FE = f"{C.P}\n   |\n   ╰{C.CC}┈{C.OG}➢ {C.G}ApkPatcher"

EX = f"{FE} -i Your_Apk_Path.apk {C.OG}"


class CustomArgumentParser(M.argparse.ArgumentParser):
    # ---------------- Error Handling ----------------
    def error(self, message):
        suggestion = ""
        for action in self._actions:
            if action.option_strings and any(option in message for option in action.option_strings):
                if action.dest == 'input':
                    suggestion = (
                        f'\n{C.FYI}{C.G} Make Sure There Is "No Extra Space" In The Folder / APK Name In The Input Text. If Yes, Then Remove Extra Space & Correct It By Renaming It.\n\n'
                        f'\n{C.INFO} With Your Certificate Flag: {C.OG}-c {C.P}( Input Your pem/crt/cert Path ){EX}-c {C.Y}certificate.cert\n\n'
                        f'\n{C.INFO} If you are using an Emulator in PC Then Use Flag: {C.OG}-e{EX}-c {C.Y}certificate.cert {C.OG}-e\n'
                    )

                elif action.dest == 'Merge':
                    suggestion = (
                        f'\n{C.INFO} Only Merge APK\n\n'
                        f'\n{C.INFO} Merge Extension {C.Y}( .apks/.xapk/.apkm )'
                        f'\n{FE}{C.OG} -m {C.G}Your_Apk_Path.apks\n'
                    )

                break

        exit(
            f'\n{C.ERROR} {message}\n'
            f'\n{suggestion}'
        )

    # ---------------- Print Help ----------------
    def print_help(self):

        super().print_help()

        print(f"\n{C.INFO} ApkPatcher Default Patch is VPN & SSL Bypass, Show Other Patch Flags List with: {C.G}ApkPatcher -O{C.C}\n")

    # ---------------- Other Patch ----------------
    def Other_Patch(self):
        print(
            f"""\n{C.X}{C.C} Other Patch Flags Help ( Keep Sequence in Mind )

 <Flags>                 {C.G}─•❀•❀ {C.C}Info Patch {C.G}❀•❀•─ {C.OG}

  -f, {C.C}--Flutter         {C.Y} ➸ {C.G}Flutter SSL Bypass {C.OG}
  -p, {C.C}--Pairip          {C.Y} ➸ {C.G}Pairip CERT SSL Bypass {C.OG}
  -pkg, {C.C}--Spoof_PKG     {C.Y} ➸ {C.G}Spoof Package Detection {C.OG}
  -x, {C.C}--Hook_CoreX      {C.Y} ➸ {C.G}Hook CoreX Flag: {C.OG}-p -x {C.P}( Only For [ arm64 ] ) {C.OG}
  -fpub, {C.C}--Pubscale      {C.Y} ➸ {C.G}Pubscale Patch ( FreeCoin / WolfCash ) {C.OG}
  -Rpub, {C.C}--Pub           {C.Y} ➸ {C.G}Pubscale Patch ( FreeCoin / WolfCash ) {C.OG}
  -dia, {C.C}--Diamond       {C.Y} ➸ {C.G}DiamondWala Vpn & Root detection bypass {C.OG}"""
        )

        user_input = input(f"\n\n{C.B}[ {C.P}* {C.B}] {C.C} Do See Example\n{C.G}  |\n  └──── {C.CC}~ y / Exit to Enter {C.G}$ : {C.Y}")

        if user_input.lower() == "y":
            print(
                f"""\n{Tag.replace("Tag", "isFlutter / isPairip")}

{C.INFO} If APK is Flutter Then Use Additional Flag: {C.OG}-f{EX}-f


{C.INFO} If APK is Pairip Then Use Additional Flag: {C.OG}-p {C.P}( Without Sign APK Use Only in VM / Multi_App ){EX}-p


{C.INFO} If APK is Pairip Then Hook CoreX Use Additional Flag: {C.OG}-p -x {C.P}( Install Directly Only For [ arm64 ] ){EX}-p -x

{Tag.replace("Tag", "Spoof PKG")}

{C.INFO} Spoof Package Detection Flag: {C.OG}-pkg {C.P}( Dex / Manifest / Res ){EX}-pkg

{Tag.replace("Tag", "Pubscale Patch")}

{C.INFO} Pubscale Patch ( FreeCoin / WolfCash ) Flag: {C.OG}-fpub{EX}-fpub


{C.INFO} Pubscale Patch ( FreeCoin / WolfCash ) Flag: {C.OG}-Rpub{EX}-Rpub

{Tag.replace("Tag", "Diamond Patch")}

{C.INFO} DiamondWala Vpn & Root detection bypass Flag: {C.OG}-dia{EX}-dia\n"""
            )

        else:
            return


# ---------------- Parse Arguments ----------------
def parse_arguments():

    args = M.sys.argv[1:]

    if '-O' in args:
        exit(CustomArgumentParser().Other_Patch())

    if any(arg.startswith('-') for arg in args):
        parser = CustomArgumentParser(description=f'{C.C}ApkPatcher v{__version__}')
    else:
        parser = M.argparse.ArgumentParser()

    group = parser.add_mutually_exclusive_group(required=True)

    group.add_argument(
        '-i',
        dest='input',
        help=f'{C.Y}➸{C.G} Input APK Path...{C.C}'
    )

    group.add_argument(
        '-m',
        dest='Merge',
        help=f'{C.Y}➸{C.G} Anti-Split ( Only Merge APK ){C.C}'
    )

    group.add_argument(
        '-C',
        dest='Credits',
        action='store_true',
        help=f'{C.Y}➸{C.G} Show Credits{C.C}'
    )

    additional = parser.add_argument_group(f'{C.OG}[ * ] Additional Flags{C.C}')

    additional.add_argument(
        '-a',
        '--APKEditor',
        action='store_true',
        help=f'{C.Y}➸ {C.G}APKEditor ( Default APKTool ){C.C}'
    )

    additional.add_argument(
        '-e',
        '--For_Emulator',
        action='store_true',
        help=f'{C.Y}➸{C.G} If using emulator on PC then use -e flag{C.C}'
    )

    additional.add_argument(
        '-c',
        dest='CA_Certificate',
        type=str,
        nargs='*',
        help=f"{C.Y}➸{C.G} Input Your HttpCanary / Reqable / ProxyPin etc. Capture APK's CA-Certificate{C.C}"
    )

    additional.add_argument(
        '-u',
        dest='unsigned_apk',
        action='store_true',
        help=f"{C.Y}➸{C.G} Keep Unsigned APK{C.C}"
    )


    # ---------------- Other Patch Flags ----------------
    parser.add_argument(
        '-f',
        '--Flutter',
        action='store_true',
        help=M.argparse.SUPPRESS
    )

    parser.add_argument(
        '-p',
        '--Pairip',
        action='store_true',
        help=M.argparse.SUPPRESS
    )

    parser.add_argument(
        '-pkg',
        '--Spoof_PKG',
        action='store_true',
        help=M.argparse.SUPPRESS
    )

    parser.add_argument(
        '-x',
        '--Hook_CoreX',
        action='store_true',
        help=M.argparse.SUPPRESS
    )

    parser.add_argument(
        '-fpub',
        '--Pubscale',
        action='store_true',
        help=M.argparse.SUPPRESS
    )

    parser.add_argument(
        '-Rpub',
        '--Pub',
        action='store_true',
        help=M.argparse.SUPPRESS
    )

    parser.add_argument(
        '-dia',
        '--Diamond',
        action='store_true',
        help=M.argparse.SUPPRESS
    )


    Ext = ('.apk', '.apks', '.apkm', '.xapk')

    fixed = []; start = None; Valid_Ext = False

    for index, option in enumerate(args):
        if option in ['-i', '-m', '-C']:
            start, fixed = index + 1, fixed + [option]
        elif start and (option.endswith(Ext) or M.os.path.isdir(option)):
            fixed, start = fixed + [' '.join(args[start:index+1])], None
            Valid_Ext = True
        elif not start:
            fixed.append(option)


    if not Valid_Ext and M.sys.argv[1:2] != ['-C']:
        print(f"\n{C.X}{C.C} Only Supported Extensions {C.G}{Ext}\n")

    print(f"\n{C.S} Input Path {C.E} {C.OG}➸❥{C.Y}", *fixed, f"{C.CC}\n")

    return parser.parse_args(fixed)
