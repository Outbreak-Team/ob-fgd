# Strata FGDs
Hammer FGD files and assets for Strata games.

The repo contains a stripped-down version of [TeamSpen210's HammerAddons](https://github.com/TeamSpen210/HammerAddons).

The version of postcompiler that ships with Portal 2: Community Edition is kept in [`StrataSource/HammerAddons`](https://github.com/StrataSource/HammerAddons), separate from the game FGDs.

## How?
1. Install Python from https://python.org/downloads. Minimum requirement is Python 3.10
2. Install Strata's fork of srctools
    ```
    python -m pip install git+https://github.com/StrataSource/srctools.git
    ```
3. EITHER
    - Double click build.bat and follow the instructions
    - Run build.bat (or execute python build.py) in a command line:
        ```
        build.bat (mode) (game)
        ```

        Valid modes are ALL, fgd, md  
        Valid games are ALL, p2ce, momentum, templategame

## What next? 
We have some basic documentation inside [docs](https://github.com/L4D-Community-Team/ob-fgd/tree/master/docs) to help you get started modifying the FGD, as well as the original [Unified FGD](https://github.com/TeamSpen210/HammerAddons/wiki/Unified-FGD) docs from HammerAddons.

## Credits
 * [TeamSpen210's HammerAddons](https://github.com/TeamSpen210/HammerAddons)
 * Some entity sprites are taken from: 
   * [The TF2 Ultimate Mapping Resource Pack](http://forums.tf2maps.net/showthread.php?t=4674)
   * [ZPS: Supplemental Hammer Icons](http://www.necrotalesgames.com/tools/index.php)
   * [ts2do's HL FGDs](http://halflife2.filefront.com/file/HalfLife_2_Upgraded_Base_FGDs;48139)
