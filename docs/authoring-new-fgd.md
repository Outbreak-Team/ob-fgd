# Authoring new FGD

## What is an FGD?
An FGD file is a file that tells Hammer what an entity is, what properties it has and what I/O it can accept. It works in conjunction with an entity's [data description](https://developer.valvesoftware.com/wiki/Data_Descriptions), which defines the metadata used by the FGD file.

This page won't go in-depth on what FGD are, or explain every part of them, however the [Valve Developer Community has an article](https://developer.valvesoftware.com/wiki/FGD) further explaining what they are and their syntax.
What this page does do, is explain how our process is different to authoring a standard FGD, and all the various features to the syntax added by [HammerAddons](https://github.com/TeamSpen210/HammerAddons), which our FGD repo is based on.  

Additional information on the features HammerAddons added to the FGD syntax can be found [on their wiki](https://github.com/TeamSpen210/HammerAddons/wiki/Unified-FGD), though keep in mind we are based off an much older version so certain features, such as resource definitions, will not be applicable.

## Adding a new entity
To add a new entity, you simply a new file inside the `/fgd` folder, for the sake of organisation it is best practice to follow the existing folder structures but it is not required for functionality.

For this example, we will pick an entity added by Left 4 Dead 2: Outbreak, `weapon_firearm_spawn`.

To start, we will create `weapon_firearm_spawn.fgd` in `/fgd/point/weapon` with the following contents:
```
@PointClass base(WeaponSpawn) 
	appliesto(OUTBREAK)
= weapon_firearm_spawn: "Spawns the specified weapon from the firearms manifest"
	[
        firearm_weapon(string) : "Weapon ID" : "any" : "Options: 'Any' or a comma-delimited string of firearm manifest script names. Leave blank for none.\n" +
                                                        "Only applicable in campaigns that use 'firearmweapons', or if director_firearm_weapon_override is set to 1."
	]
```

This defines an entity with the class `weapon_firearm_spawn`, exclusive to Left 4 Dead 2: Outbreak as defined in the `appliesto`

When defining your entity, you must start with either `@PointClass`, `@SolidClass`, or `@BaseClass`, optionally followed by any bases and helpers. In our example, we used `/fgd/bases/WeaponSpawn.fgd`, which is exclusive to Left 4 Dead 2: Outbreak.  

We then define `appliesto`, a HammerAddons specific helper, to only apply our class when we're building Left 4 Dead 2: Outbreak. You can read more about `appliesto` in the [Tags](tags.md) documentation.


