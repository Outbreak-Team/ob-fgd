"""
Handles executing the build workflow for fgd and markdown

@todo(erin): Logging colors
"""

import sys
import os
import argparse
import subprocess
import shutil

#
# CONFIG
#

# These names are the ones specified inside unify_fgd.py
GAMES = ['momentum', 'p2ce', 'templategame', 'outbreak']

# If new modes are added, modify build_game
MODES = ['fgd', 'md']

BUILD_DIR = 'build'
BUILD_MD_DIR = 'build_md'

# All folders to ignore, *_(game) is automatically added in Main
HAMMER_IGNORES = ['scripts', 'cfg_*']

# Overrides for variables such as the fgd output can be customised depending on game.
# The main key must be the same as the name specified in GAMES
GAME_OVERRIDES = {
    'p2ce': {
        # Specifies the output name for the resulting fgd, e.g. build/p2ce/(name).fgd. Default: (game)
        #'fgd_output_name': 'p2ce',

        # Output folder name for the specified game, e.g. build/(name)/p2ce.fgd. Default: (game)
        #'fgd_output_folder': 'p2ce',
        
        # Extra options to pass to the FGD mode
        'fgd_extra_args': [
            '--extra', 'patch_postcompiler.fgd'
        ],

        # Output folder name for the specified game, e.g. build/(name). Default: (game)
        #'md_output_folder': 'p2ce',

        # Tags are applied to fgd and markdown modes
        'tags': [
            'srctools'
        ]
    },
    'outbreak': {
        'fgd_output_name': 'l4d2outbreak',
        'fgd_output_folder': 'l4d2outbreak',
        'md_output_folder': 'l4d2outbreak'
    }
}

#
# Main Program
#

full_build_dir = os.path.abspath(BUILD_DIR)
full_build_md_dir = os.path.abspath(BUILD_MD_DIR)

def get_override_var(game: str, key: str):
    if game in GAME_OVERRIDES and key in GAME_OVERRIDES[game]:
        return GAME_OVERRIDES[game][key]

    # Return empty, code should handle empty cases by doing nothing with it
    return None

def clean_hammer():
    shutil.rmtree(f'{full_build_dir}/hammer', ignore_errors=True)

def clean_fgd():
    shutil.rmtree(full_build_dir, ignore_errors=True)

def clean_md():
    shutil.rmtree(full_build_md_dir, ignore_errors=True)


def copy_hammer_files(game: str):
    print(f'Copying hammer files for {game}')

    clean_hammer()

    # Copy all files excluding out ignores
    shutil.copytree(f'hammer', f'{full_build_dir}/hammer', ignore=shutil.ignore_patterns(*HAMMER_IGNORES))

    # Copy over cfg_game
    shutil.copytree(f'hammer/cfg_{game}', f'{full_build_dir}/hammer/cfg', dirs_exist_ok=True)

def build_game_fgd(game: str):
    print(f'Building fgd for {game}')

    # Hammer files don't require any overrides
    copy_hammer_files(game)

    # Get all our valid options here
    extra_args = get_override_var(game, 'fgd_extra_args')
    tags = get_override_var(game, 'tags')
    override_output_folder = get_override_var(game, 'fgd_output_folder')
    override_output_name = get_override_var(game, 'fgd_output_name')

    cmd = [
        'python',
        'unify_fgd.py',
        'exp',
        game,
    ]

    # Insert extra args before exp (index 2)
    if extra_args is not None:
        cmd = cmd[:2] + extra_args + cmd[2:]

    # Insert our tags
    if tags is not None:
        cmd = cmd + tags

    # Insert our build output
    build_folder = game if override_output_folder is None else override_output_folder
    build_name = game if override_output_name is None else override_output_name

    os.makedirs(f'{full_build_dir}/{build_folder}', exist_ok=True)

    cmd = cmd + ['-o', f'{full_build_dir}/{build_folder}/{build_name}.fgd']

    ret = subprocess.call(cmd)

    if ret != 0:
        print(f'ERROR: Failed to build fgd for {game}. Error code {ret}')

def build_game_md(game: str):
    print(f'Building markdown for {game}')

    # Get all our valid options here
    tags = get_override_var(game, 'tags')
    override_output_folder = get_override_var(game, 'md_output_folder')

    cmd = [
        'python',
        'unify_fgd.py',
        'expmd',
        game,
    ]

    # Insert our tags
    if tags is not None:
        cmd = cmd + tags

    # Insert our build output
    build_folder = game if override_output_folder is None else override_output_folder

    os.makedirs(f'{full_build_md_dir}/{build_folder}', exist_ok=True)

    cmd = cmd + ['-o', f'{full_build_md_dir}/{build_folder}']

    ret = subprocess.call(cmd)

    if ret != 0:
        print(f'ERROR: Failed to build markdown for {game}. Error code {ret}')

def build_game(game: str, mode: str):

    if mode == 'ALL':
        build_game_fgd(game)
        build_game_md(game)
    elif mode == 'fgd':
        build_game_fgd(game)
    elif mode == 'md':
        build_game_md(game)

    print(f'Finishing building {game}')

def main(args: list[str] = None):
    parser = argparse.ArgumentParser()
    
    parser.add_argument(
        'mode',
        help='What mode to execute. Specify ALL to execute all possible options.',
        choices=['ALL'] + MODES
    )

    parser.add_argument(
        'game',
        help='What game to build. Specify ALL to build all possible games with the set mode.',
        choices=['ALL'] + GAMES
    )

    result = parser.parse_args(args)

    if result.mode is None:
        parser.print_help()
        return

    # Add all game exclusions
    for x in GAMES:
        HAMMER_IGNORES.append(f'*_{x}')

    # Clean at the very start, so we don't clean other games
    # when running with game == ALL
    if result.mode == 'fgd':
        clean_fgd()
    elif result.mode == 'md':
        clean_md()
    else:
        clean_fgd()
        clean_md()

    if result.game == 'ALL':
        for x in GAMES:
            build_game(x, result.mode)
    else:
        build_game(result.game, result.mode)

if __name__ == '__main__':
    main(sys.argv[1:])