from typing import Optional, Any
from BaseClasses import MultiWorld


# Use this if you want to override the default behavior of is_option_enabled
# Return True to enable the category, False to disable it, or None to use the default behavior
def before_is_category_enabled(multiworld: MultiWorld, player: int, category_name: str) -> Optional[bool]:
    # Assign the Nightguards in Nightguard Select to their respective Items and Checks, which also allows them to be disabled if they are absent from the Nightguard Select list.
    if category_name == "Jeremy's Content":
        return ("Jeremy" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Mike's Content":
        return ("Mike" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Vanessa's Content":
        return ("Vanessa" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Fritz's Content":
        return ("Fritz" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Vannabelle's Content":
        return ("Vannabelle" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Michael's Content":
        return ("Michael" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "The Boss' Content":
        return ("The Boss" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Billy's Content":
        return ("Billy" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Clark Fixy's Content":
        return ("Clark Fixy" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Fredsweeper Frank's Content":
        return ("Fredsweeper Frank" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Henry's Content":
        return ("Henry" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "William's Content":
        return ("William" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Edwin's Content":
        return ("Edwin" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Fiona's Content":
        return ("Fiona" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Hudson's Content":
        return ("Hudson" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Elizabeth's Content":
        return ("Elizabeth" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Cassie's Content":
        return ("Cassie" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Mary's Content":
        return ("Mary" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Strings' Content":
        return ("Strings" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Sally's Content":
        return ("Sally" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Old Man Consequences' Content":
        return ("Old Man Consequences" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Amy's Content":
        return ("Amy" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Andrew's Content":
        return ("Andrew" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Batman's Content":
        return ("Batman" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Charles Calvin's Content":
        return ("Charles Calvin" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Davdavmas' Content":
        return ("Davdavmas" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Dog Man's Content":
        return ("Dog Man" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Dowser's Content":
        return ("Dowser" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Eevee's Content":
        return ("Eevee" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Fox McCloud's Content":
        return ("Fox McCloud" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Garfield's Content":
        return ("Garfield" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Girlfriend's Content":
        return ("Girlfriend" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Grike's Content":
        return ("Grike" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Hornet's Content":
        return ("Hornet" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Karen's Content":
        return ("Karen" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Kasane Teto's Content":
        return ("Kasane Teto" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Magolor's Content":
        return ("Magolor" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Muffin's Content":
        return ("Muffin" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Nebula Seiun's Content":
        return ("Nebula Seiun" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Niko's Content":
        return ("Niko" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Ori's Content":
        return ("Ori" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Phantom's Content":
        return ("Phantom" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Sonic's Content":
        return ("Sonic" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Uzi Doorman's Content":
        return ("Uzi Doorman" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Wario's Content":
        return ("Wario" in multiworld.worlds[player].options.nightguard_select.value)
    return None

# Use this if you want to override the default behavior of is_option_enabled
# Return True to enable the item, False to disable it, or None to use the default behavior
def before_is_item_enabled(multiworld: MultiWorld, player: int, item:  dict[str, Any]) -> Optional[bool]:
    return None

# Use this if you want to override the default behavior of is_option_enabled
# Return True to enable the location, False to disable it, or None to use the default behavior
def before_is_location_enabled(multiworld: MultiWorld, player: int, location:  dict[str, Any]) -> Optional[bool]:
    return None

# Use this if you want to override the default behavior of is_option_enabled
# Return True to enable the event, False to disable it, or None to use the default behavior
def before_is_event_enabled(multiworld: MultiWorld, player: int, event:  dict[str, Any]) -> Optional[bool]:
    return None
