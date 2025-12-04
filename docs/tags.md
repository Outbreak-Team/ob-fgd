# Tags
In HammerAddons, there is a system to define what "features" a game has. In the context of an FGD, this means including or excluding entities or keyvalues based on assigned tags

## Adding new tags
Tags are arbitrary, and don't require defining anywhere, however the game must define what tags it uses. You can find all the tags used by games inside unify_fgd.py. Adding a new one to a game is as simple as just adding a new value to the Python list.

## Using tags in FGDs
You can use tags in either of two ways:
1. To define an entity to only be compiled in a certain configuration
2. To define a keyvalue to only be compiled in certain configurations

Multiple tags can be defined on an entity or keyvalue. To have finer control over behavior, tags can have a prefix:
- For unprefixed tags, at least one of them must be true to succeed. For example, `[OUTBREAK, P2CE]` would compile for either Left 4 Dead 2: Outbreak, or Portal 2: Community Edition
- Adding `+` to the front of you tag, denotes that this flag must be present to succeed. For example, `[+USE_AI, OUTBREAK, P2CE]` would match any of the two games **and** the `USE_AI` tag.
- Adding either `-` or `!` means that this tag must **not** be present. For example, `[!OUTBREAK]` would match any other game other than Left 4 Dead 2: Outbreak.

### `appliesto`
The `appliesto` helper controls what configurations this entity is compiled, for example:
- `appliesto(OUTBREAK)` - Only compiles the entity when we are building Left 4 Dead 2: Outbreak.
- `appliesto(+USE_AI, OUTBREAK, P2CE)` - Only compiles the entity when we are building Left 4 Dead 2: Outbreak or Portal 2: Community Edition with `USE_AI`.

### Key Values
You can apply tags to various keyvalues to control what games they're compiled in, or even game specific defaults. The tag must be defined after the keyvalue name, but before the type.

For example, if you have a keyvalue but want a different default for a specific game you would do:
```
    my_string[!OUTBREAK](string) : "MyString" : "DefaultValueForAllGames"
    my_string[OUTBREAK](string) : "MyString" : "DefaultValueForOutbreak"
```

## Valid Tags
- `OUTBREAK`
- `MOMENTUM`
- `P2CE`
- `P1`
- `P2`
- `L4D2`
- `INST_IO`
- `PROPCOMBINE`
- `VSCRIPT`
- `TF2_ENTITIES`
- `HL2_ENTITIES`
- `USE_VEHICLES`
- `USE_PORTALS`
- `USE_NAV_MESH`
- `USE_AI`
- `USE_SAVE_RESTORE`
- `USE_ENTITY_FREEZE`
- `USE_MULTIPLAYER`
- `USE_TEAM`
- `USE_SLOWTIME`
- `USE_NEXTBOT`

## Special Tags
### `engine`
The `engine` tag is used for various special purposes, it mainly indicates that the property is not used by the game itself or does not use a keyvalue.  
Typical applications include marking hammer preview options, such as a model preview that does not appear in game.

More info on the engine tag, can be found on the [HammerAddons wiki](https://github.com/TeamSpen210/HammerAddons/wiki/Unified-FGD#the-engine-tag).
