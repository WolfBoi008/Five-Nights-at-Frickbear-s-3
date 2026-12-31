# Object classes from AP core, to represent an entire MultiWorld and this individual World that's part of it
from typing import Any
from worlds.AutoWorld import World
from BaseClasses import MultiWorld, CollectionState, Item, ItemClassification
from Options import OptionError

# Object classes from Manual -- extending AP core -- representing items and locations that are used in generation
from ..Items import ManualItem
from ..Locations import ManualLocation

# Raw JSON data from the Manual apworld, respectively:
#          data/game.json, data/items.json, data/locations.json, data/regions.json
#
from ..Data import game_table, item_table, location_table, region_table

# These helper methods allow you to determine if an option has been set, or what its value is, for any player in the multiworld
from ..Helpers import is_option_enabled, get_option_value, format_state_prog_items_key, ProgItemsCat, remove_specific_item

# calling logging.info("message") anywhere below in this file will output the message to both console and log file
import logging

########################################################################################
## Order of method calls when the world generates:
##    1. create_regions - Creates regions and locations
##    2. create_items - Creates the item pool
##    3. set_rules - Creates rules for accessing regions and locations
##    4. generate_basic - Runs any post item pool options, like place item/category
##    5. pre_fill - Creates the victory location
##
## The create_item method is used by plando and start_inventory settings to create an item from an item name.
## The fill_slot_data method will be used to send data to the Manual client for later use, like deathlink.
########################################################################################



# Use this function to change the valid filler items to be created to replace item links or starting items.
# Default value is the `filler_item_name` from game.json
def hook_get_filler_item_name(world: World, multiworld: MultiWorld, player: int) -> str | bool:
    return False

Starting_Nightguards = [
    "Jeremy",
    "Mike",
    "Vanessa",
    "Fritz",
    "Vannabelle",
    "Michael",
    "The Boss",
    "Billy",
    "Clark Fixy",
    "Fredsweeper Frank",
    "Henry",
    "William",
    "Edwin",
    "Fiona",
    "Hudson",
    "Elizabeth",
    "Cassie",
    "Mary",
    "Strings",
    "Sally",
    "Old Man Consequences",
    "Andrew",
    "Charles Calvin",
    "Dog Man",
    "Dowser",
    "Eevee",
    "Fox McCloud",
    "Garfield",
    "Grike",
    "Niko",
    "Sonic"
]

def before_generate_early(world: World, multiworld: MultiWorld, player: int) -> None:
    """
    This is the earliest hook called during generation, before anything else is done.
    Use it to check or modify incompatible options, or to set up variables for later use.
    """
    # If you set your Starting Nightguard to someone who isn't in your set of selected Nightguards, force generation to fail with a custom message explaining the problem.
    if Starting_Nightguards[world.options.starting_nightguard.value] not in world.options.nightguard_select.value:
        raise OptionError(f"ALERT! Generation has been stopped because {world.player_name} has set their Starting Nightguard to a Nightguard that is NOT currently in their selection of Nightguards that are part of their Multiworld. Please either add them to the selection of Nightguards or choose a different Starting Nightguard.")
    # If you have Multi-Round 10 as your Goal and you have less Nightguards activated than Nightguards that need to beat Round 10 for your Goal (via the Multi-Round 10 Goal Count Option), force generation to fail with a custom message explaining the problem.
    if world.options.goal.value >= 2 and world.options.multi_round_10_goal_count.value > len(set(world.options.nightguard_select.value)):
        raise OptionError(f"ALERT! Generation has been stopped because {world.player_name} has less activated Nightguards in Nightguard Select than they need for them to complete their Multi-Round 10 Goal. Please either lower the number of Nightguards required for Goal or add more Nightguards to the Multiworld.")
    pass

# Called before regions and locations are created. Not clear why you'd want this, but it's here. Victory location is included, but Victory event is not placed yet.
def before_create_regions(world: World, multiworld: MultiWorld, player: int):
    # If Round Type is set to Global, remove the Nightguard-Specific Rounds.
    if world.options.round_type.value == 0:
        world.options.nightguard_specific_rounds.value = False
    # Same as above, but vice versa.
    if world.options.round_type.value == 1:
            world.options.global_rounds.value = False
    # If you set Custom Night Challenges to Disabled, disable both Standard and Special Custom Presets.
    if world.options.custom_night_challenges.value == 0:
        world.options.standard_presets.value = False
        world.options.special_presets.value = False
    # If you set Custom Night Challenges to Standard Only, disable the Special Custom Presets.
    if world.options.custom_night_challenges.value == 1:
        world.options.special_presets.value = False
    # If you set Custom Night Challenges to Special Only, disable the Standard Custom Presets.
    if world.options.custom_night_challenges.value == 2:
        world.options.standard_presets.value = False
    pass

# Called after regions and locations are created, in case you want to see or modify that information. Victory location is included.
def after_create_regions(world: World, multiworld: MultiWorld, player: int):
    # Use this hook to remove locations from the world
    locationNamesToRemove: list[str] = [] # List of location names

    # Add your code here to calculate which locations to remove

    for region in multiworld.regions:
        if region.player == player:
            for location in list(region.locations):
                if location.name in locationNamesToRemove:
                    region.locations.remove(location)

# This hook allows you to access the item names & counts before the items are created. Use this to increase/decrease the amount of a specific item in the pool
# Valid item_config key/values:
# {"Item Name": 5} <- This will create qty 5 items using all the default settings
# {"Item Name": {"useful": 7}} <- This will create qty 7 items and force them to be classified as useful
# {"Item Name": {"progression": 2, "useful": 1}} <- This will create 3 items, with 2 classified as progression and 1 as useful
# {"Item Name": {0b0110: 5}} <- If you know the special flag for the item classes, you can also define non-standard options. This setup
#       will create 5 items that are the "useful trap" class
# {"Item Name": {ItemClassification.useful: 5}} <- You can also use the classification directly
def before_create_items_all(item_config: dict[str, int|dict], world: World, multiworld: MultiWorld, player: int) -> dict[str, int|dict]:
    return item_config

# The item pool before starting items are processed, in case you want to see the raw item pool at that stage
def before_create_items_starting(item_pool: list, world: World, multiworld: MultiWorld, player: int) -> list:
    return item_pool

# The item pool after starting items are processed but before filler is added, in case you want to see the raw item pool at that stage
def before_create_items_filler(item_pool: list, world: World, multiworld: MultiWorld, player: int) -> list:
    starting_items = []
    # Check what Nightguard was selected in the Starting Nightguard Option and add them to the Starting Inventory.
    starting_items.append(Starting_Nightguards[world.options.starting_nightguard.value])

    # Add a number of Progressive Lower Difficulty Items to Starting Inventory based on what was selected in the Starting Difficulty Option.
    Easy = ["Progressive Lower Difficulty", "Progressive Lower Difficulty", "Progressive Lower Difficulty", "Progressive Lower Difficulty",]
    Normal = ["Progressive Lower Difficulty", "Progressive Lower Difficulty", "Progressive Lower Difficulty"]
    Hard = ["Progressive Lower Difficulty", "Progressive Lower Difficulty"]
    Lunatic = ["Progressive Lower Difficulty"]
    if world.options.starting_difficulty.value == 0:
        starting_items.extend(Easy)
    elif world.options.starting_difficulty.value == 1:
        starting_items.extend(Normal)
    elif world.options.starting_difficulty.value == 2:
        starting_items.extend(Hard)
    elif world.options.starting_difficulty.value == 3:
        starting_items.extend(Lunatic)

    # Check what was selected in the Shops Option and, if needed, update Starting Inventory accordingly.
    Starting_Shops = ["Rockstar Freddy", "Rockstar Bonnie", "Rockstar Chica"]
    Shops = ["Rockstar Freddy", "Rockstar Bonnie", "Rockstar Chica", "Rockstar Foxy", "El Chip", "Nurse Dollie", "Tipsy Bird", 
    "Browboy", "The Bobbiedots", "Morse the Mole", "Carnie", "FazEnt Representative", "Eleanor"]
    if world.options.shops.value == 0:
        starting_items.extend(Shops)
    elif world.options.shops.value == 1:
        starting_items.extend(Starting_Shops)

    # Check what was selected in the Ultra Items Option and, if needed, update Starting Inventory accordingly.
    Ultra_Items = ["Ultra Clock", "Ultra Battery", "Ultra Snowcone", "Ultra Cupcake", "Ultra Beartrap", "Ultra Doorway", "Ultra Dice", "Ultra Giftbox", "Ultra Picker", "Ultra Deathcoin", "Ultra Mimic Ball", "Ultra Bomb"]
    if world.options.ultra_items.value == False:
        starting_items.extend(Ultra_Items)

    # Check what was selected in the Upgrades Option and, if needed, update Starting Inventory accordingly.
    Upgrades = ["Progressive Overcharge", "Progressive Overcharge", "Power Hour", "Progressive Mini Multiplier", "Progressive Mini Multiplier", "Progressive Mini Multiplier", "Progressive Employee Discount", "Progressive Employee Discount", "Progressive Backdoor Trading", "Progressive Backdoor Trading", "Progressive Backdoor Trading", "Progressive Cam Radar", "Progressive Cam Radar", "Progressive Superfan", "Progressive Superfan", "Progressive Head Start", "Progressive Head Start", "Late Start", "Progressive Overstock", "Progressive Overstock", "Progressive Early Investment", "Progressive Early Investment", "Progressive Early Investment", "Tasty Investment", "Progressive Felix's Loan", "Progressive Felix's Loan", "Progressive Felix's Loan", "Fuzzy Dice", "Upgrade Commander", "Progressive Power AC", "Progressive Power AC", "Progressive Bear Change", "Progressive Bear Change", "Progressive All Ears", "Progressive All Ears", "Progressive Retina Burner", "Progressive Retina Burner", "Spawnkiller", "Progressive Crud-2-Cash", "Progressive Crud-2-Cash", "New Bulbs", "Progressive Elongator", "Progressive Elongator", "Midas Touch", "Progressive Supply Closet", "Progressive Supply Closet", "Block1", "Progressive FredTV", "Progressive FredTV", "Progressive Improved Insulation", "Progressive Improved Insulation", "Flashcart", "Progressive Lockdown Protocol", "Progressive Lockdown Protocol", "Progressive Lockdown Protocol", "Progressive Surround Sound", "Progressive Surround Sound", "R.A.S.C.", "Progressive Mini-Reaper", "Progressive Mini-Reaper"]
    if world.options.upgrades.value == False:
        starting_items.extend(Upgrades)

    # Check what was selected in the Minigames Option and, if needed, update Starting Inventory accordingly.
    Starting_Minigames = ["Air Adventure Cartridge", "Chomping With Chica Cartridge", "Mangle Tangle Mania Cartridge"]
    Minigames = ["Fredsweeper Cartridge", "Air Adventure Cartridge", "Chomping With Chica Cartridge", "Puppet Patrol Cartridge", "Hare Pairs Cartridge", "Pirate Plunder Cartridge", "Circus Sorter Cartridge", "Golden Fredsweeper Cartridge", "Mangle Tangle Mania Cartridge", "Cupcake Clicker Cartridge", "Scott's Slots Cartridge", "Tipsy Tapper Cartridge", "Midnight Motorist Cartridge", "DoofPix Cartridge", "Trash Stacker Cartridge", "Endo Chase Cartridge"]
    if world.options.minigames.value == 0:
        starting_items.extend(Minigames)
    elif world.options.minigames.value == 1:
        starting_items.extend(Starting_Minigames)

    for itemName in starting_items:
        item = next(i for i in item_pool if i.name == itemName)
        multiworld.push_precollected(item)
        item_pool.remove(item)
    return item_pool

    # Use this hook to remove items from the item pool
    itemNamesToRemove: list[str] = [] # List of item names

    # Add your code here to calculate which items to remove.
    #
    # Because multiple copies of an item can exist, you need to add an item name
    # to the list multiple times if you want to remove multiple copies of it.

    for itemName in itemNamesToRemove:
        item = next(i for i in item_pool if i.name == itemName)
        remove_specific_item(item_pool, item)

    return item_pool

    # Some other useful hook options:

    ## Place an item at a specific location
    # location = next(l for l in multiworld.get_unfilled_locations(player=player) if l.name == "Location Name")
    # item_to_place = next(i for i in item_pool if i.name == "Item Name")
    # location.place_locked_item(item_to_place)
    # remove_specific_item(item_pool, item_to_place)

# The complete item pool prior to being set for generation is provided here, in case you want to make changes to it
def after_create_items(item_pool: list, world: World, multiworld: MultiWorld, player: int) -> list:
    for item in item_pool:
        # Make Progressive Felix's Loan Useful instead of Progression if Jumpscaresanity is disabled. Would also change King's Prize, but Amy uses it so that gets checked further down.
        if world.options.jumpscaresanity.value == False and item.name == "Progressive Felix's Loan":
            item.classification = ItemClassification.useful

        # If any of the hidden Nightguards are not present in Nightguard Select, change them into Filler Items.
        if "Amy" not in world.options.nightguard_select.value and item.name == "Amy":
            item.classification = ItemClassification.filler
        if "Batman" not in world.options.nightguard_select.value and item.name == "Batman":
            item.classification = ItemClassification.filler
        if "Davdavmas" not in world.options.nightguard_select.value and item.name == "Davdavmas":
            item.classification = ItemClassification.filler
        if "Girlfriend" not in world.options.nightguard_select.value and item.name == "Girlfriend":
            item.classification = ItemClassification.filler
        if "Hornet" not in world.options.nightguard_select.value and item.name == "Hornet":
            item.classification = ItemClassification.filler
        if "Karen" not in world.options.nightguard_select.value and item.name == "Karen":
            item.classification = ItemClassification.filler
        if "Kasane Teto" not in world.options.nightguard_select.value and item.name == "Kasane Teto":
            item.classification = ItemClassification.filler
        if "Magolor" not in world.options.nightguard_select.value and item.name == "Magolor":
            item.classification = ItemClassification.filler
        if "Muffin" not in world.options.nightguard_select.value and item.name == "Muffin":
            item.classification = ItemClassification.filler
        if "Nebula Seiun" not in world.options.nightguard_select.value and item.name == "Nebula Seiun":
            item.classification = ItemClassification.filler
        if "Ori" not in world.options.nightguard_select.value and item.name == "Ori":
            item.classification = ItemClassification.filler
        if "Phantom" not in world.options.nightguard_select.value and item.name == "Phantom":
            item.classification = ItemClassification.filler
        if "Uzi Doorman" not in world.options.nightguard_select.value and item.name == "Uzi Doorman":
            item.classification = ItemClassification.filler
        if "Wario" not in world.options.nightguard_select.value and item.name == "Wario":
            item.classification = ItemClassification.filler

        # If Billy is not present in Nightguard Select, change Progressive FredTV into a Useful Item.
        if "Billy" not in world.options.nightguard_select.value and item.name == "Progressive FredTV":
            item.classification = ItemClassification.useful
        # If William and Batman are not present in Nightguard Select, change Beartrap into a Useful Item.
        if "William" not in world.options.nightguard_select.value and "Batman" not in world.options.nightguard_select.value and item.name == "Beartrap":
            item.classification = ItemClassification.useful
        # If Amy is not present in Nightguard Select, change Midas Touch into a Useful Item.
        if "Amy" not in world.options.nightguard_select.value and item.name == "Midas Touch":
            item.classification = ItemClassification.useful
        # If Jumpscaresanity is disabled and Amy is not present in Nightguard Select, change King's Prize into a Useful Item.
        if world.options.jumpscaresanity.value == False and "Amy" not in world.options.nightguard_select.value and item.name == "King's Prize":
            item.classification = ItemClassification.useful
        # If Batman is not present in Nightguard Select, change Block1 and Progressive Early Investment into Useful Items.
        if "Batman" not in world.options.nightguard_select.value and item.name in ("Block1", "Progressive Early Investment"):
            item.classification = ItemClassification.useful
        # If Batman, Davdavmas, Girlfriend, and Muffin are not present in Nightguard Select, change Progressive All Ears into a Useful Item.
        if "Batman" not in world.options.nightguard_select.value and "Davdavmas" not in world.options.nightguard_select.value and "Girlfriend" not in world.options.nightguard_select.value and "Muffin" not in world.options.nightguard_select.value and item.name == "Progressive All Ears":
            item.classification = ItemClassification.useful
        # If Charles Calvin is not present in Nightguard Select, change Progressive Cam Radar and R.A.S.C. into Useful Items.
        if "Charles Calvin" not in world.options.nightguard_select.value and item.name in ("Progressive Cam Radar", "R.A.S.C."):
            item.classification = ItemClassification.useful
        # If Davdavmas is not present in Nightguard Select, change Progressive Superfan and Progressive Power AC into Useful Items.
        if "Davdavmas" not in world.options.nightguard_select.value and item.name in ("Progressive Superfan", "Progressive Power AC"):
            item.classification = ItemClassification.useful
        # If Davdavmas and Phantom are not present in Nightguard Select, change Spawnkiller and Deathcoin into Useful Items.
        if "Davdavmas" not in world.options.nightguard_select.value and "Phantom" not in world.options.nightguard_select.value and item.name in ("Spawnkiller", "Deathcoin"):
            item.classification = ItemClassification.useful
        # If Davdavmas, Magolor, and Nebula Seiun are not present in Nightguard Select, change Flashcart into a Useful Item.
        if "Davdavmas" not in world.options.nightguard_select.value and "Magolor" not in world.options.nightguard_select.value and "Nebula Seiun" not in world.options.nightguard_select.value and item.name == "Flashcart":
            item.classification = ItemClassification.useful
        # If Davdavmas, Dog Man, and Nebula Seiun are not present in Nightguard Select, change Progressive Backdoor Trading into a Useful Item.
        if "Davdavmas" not in world.options.nightguard_select.value and "Dog Man" not in world.options.nightguard_select.value and "Nebula Seiun" not in world.options.nightguard_select.value and item.name == "Progressive Backdoor Trading":
            item.classification = ItemClassification.useful
        # If Garfield is not present in Nightguard Select, change Ultra Cupcake into a Useful Item.
        if "Garfield" not in world.options.nightguard_select.value and item.name == "Ultra Cupcake":
            item.classification = ItemClassification.useful
        # If Kasane Teto is not present in Nightguard Select, change Progressive Surround Sound into a Useful Item.
        if "Kasane Teto" not in world.options.nightguard_select.value and item.name == "Progressive Surround Sound":
            item.classification = ItemClassification.useful
        # If Nebula Seiun is not present in Nightguard Select, change Ultra Doorway, Ultra Dice, Ultra Picker, and Ultra Deathcoin into Useful Items.
        if "Nebula Seiun" not in world.options.nightguard_select.value and item.name in ("Ultra Doorway", "Ultra Dice", "Ultra Picker", "Ultra Deathcoin"):
            item.classification = ItemClassification.useful
        # If Niko is not present in Nightguard Select, change Ultra Bomb into a Useful Item.
        if "Niko" not in world.options.nightguard_select.value and item.name == "Ultra Bomb":
            item.classification = ItemClassification.useful
        # If Ori is not present in Nightguard Select, change New Bulbs into a Useful Item.
        if "Ori" not in world.options.nightguard_select.value and item.name == "New Bulbs":
            item.classification = ItemClassification.useful
        # If Niko and Ori are not present in Nightguard Select, change Progressive Retina Burner into a Useful Item.
        if "Niko" not in world.options.nightguard_select.value and "Ori" not in world.options.nightguard_select.value and item.name == "Progressive Retina Burner":
            item.classification = ItemClassification.useful
        # If Phantom is not present in Nightguard Select, change Ultra Giftbox into a Useful Item.
        if "Phantom" not in world.options.nightguard_select.value and item.name == "Ultra Giftbox":
            item.classification = ItemClassification.useful
        # If Uzi Doorman is not present in Nightguard Select, change Progressive Lockdown Protocol into a Useful Item.
        if "Uzi Doorman" not in world.options.nightguard_select.value and item.name == "Progressive Lockdown Protocol":
            item.classification = ItemClassification.useful
    return item_pool

# Called before rules for accessing regions and locations are created. Not clear why you'd want this, but it's here.
def before_set_rules(world: World, multiworld: MultiWorld, player: int):
    pass

# Called after rules for accessing regions and locations are created, in case you want to see or modify that information.
def after_set_rules(world: World, multiworld: MultiWorld, player: int):
    # Use this hook to modify the access rules for a given location

    def Example_Rule(state: CollectionState) -> bool:
        # Calculated rules take a CollectionState object and return a boolean
        # True if the player can access the location
        # CollectionState is defined in BaseClasses
        return True

    ## Common functions:
    # location = world.get_location(location_name, player)
    # location.access_rule = Example_Rule

    ## Combine rules:
    # old_rule = location.access_rule
    # location.access_rule = lambda state: old_rule(state) and Example_Rule(state)
    # OR
    # location.access_rule = lambda state: old_rule(state) or Example_Rule(state)

# The item name to create is provided before the item is created, in case you want to make changes to it
def before_create_item(item_name: str, world: World, multiworld: MultiWorld, player: int) -> str:
    return item_name

# The item that was created is provided after creation, in case you want to modify the item
def after_create_item(item: ManualItem, world: World, multiworld: MultiWorld, player: int) -> ManualItem:
    return item

# This method is run towards the end of pre-generation, before the place_item options have been handled and before AP generation occurs
def before_generate_basic(world: World, multiworld: MultiWorld, player: int):
    pass

# This method is run at the very end of pre-generation, once the place_item options have been handled and before AP generation occurs
def after_generate_basic(world: World, multiworld: MultiWorld, player: int):
    pass

# This method is run every time an item is added to the state, can be used to modify the value of an item.
# IMPORTANT! Any changes made in this hook must be cancelled/undone in after_remove_item
def after_collect_item(world: World, state: CollectionState, Changed: bool, item: Item):
    # the following let you add to the Potato Item Value count
    # if item.name == "Cooked Potato":
    #     state.prog_items[item.player][format_state_prog_items_key(ProgItemsCat.VALUE, "Potato")] += 1
    pass

# This method is run every time an item is removed from the state, can be used to modify the value of an item.
# IMPORTANT! Any changes made in this hook must be first done in after_collect_item
def after_remove_item(world: World, state: CollectionState, Changed: bool, item: Item):
    # the following let you undo the addition to the Potato Item Value count
    # if item.name == "Cooked Potato":
    #     state.prog_items[item.player][format_state_prog_items_key(ProgItemsCat.VALUE, "Potato")] -= 1
    pass


# This is called before slot data is set and provides an empty dict ({}), in case you want to modify it before Manual does
def before_fill_slot_data(slot_data: dict, world: World, multiworld: MultiWorld, player: int) -> dict:
    return slot_data

# This is called after slot data is set and provides the slot data at the time, in case you want to check and modify it after Manual is done with it
def after_fill_slot_data(slot_data: dict, world: World, multiworld: MultiWorld, player: int) -> dict:
    return slot_data

# This is called right at the end, in case you want to write stuff to the spoiler log
def before_write_spoiler(world: World, multiworld: MultiWorld, spoiler_handle) -> None:
    pass

# This is called when you want to add information to the hint text
def before_extend_hint_information(hint_data: dict[int, dict[int, str]], world: World, multiworld: MultiWorld, player: int) -> None:

    ### Example way to use this hook:
    # if player not in hint_data:
    #     hint_data.update({player: {}})
    # for location in multiworld.get_locations(player):
    #     if not location.address:
    #         continue
    #
    #     use this section to calculate the hint string
    #
    #     hint_data[player][location.address] = hint_string

    pass

def after_extend_hint_information(hint_data: dict[int, dict[int, str]], world: World, multiworld: MultiWorld, player: int) -> None:
    pass

def hook_interpret_slot_data(world: World, player: int, slot_data: dict[str, Any]) -> dict[str, Any]:
    """
        Called when Universal Tracker wants to perform a fake generation
        Use this if you want to use or modify the slot_data for passed into re_gen_passthrough
    """
    return slot_data
