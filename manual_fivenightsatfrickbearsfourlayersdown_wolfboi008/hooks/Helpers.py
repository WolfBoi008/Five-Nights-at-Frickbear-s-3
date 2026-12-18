from typing import Optional, Any
from BaseClasses import MultiWorld


# Use this if you want to override the default behavior of is_option_enabled
# Return True to enable the category, False to disable it, or None to use the default behavior
def before_is_category_enabled(multiworld: MultiWorld, player: int, category_name: str) -> Optional[bool]:
    # Assign the Nightguards in Nightguard Select to their respective Items and Checks, which also allows them to be disabled if they are absent from the Nightguard Select list.
    if category_name == "Jeremy":
        return ("Jeremy" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Mike":
        return ("Mike" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Vanessa":
        return ("Vanessa" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Fritz":
        return ("Fritz" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Vannabelle":
        return ("Vannabelle" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Michael":
        return ("Michael" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "The Boss":
        return ("The Boss" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Billy":
        return ("Billy" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Clark Fixy":
        return ("Clark Fixy" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Fredsweeper Frank":
        return ("Fredsweeper Frank" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Henry":
        return ("Henry" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "William":
        return ("William" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Edwin":
        return ("Edwin" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Fiona":
        return ("Fiona" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Hudson":
        return ("Hudson" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Elizabeth":
        return ("Elizabeth" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Cassie":
        return ("Cassie" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Mary":
        return ("Mary" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Strings":
        return ("Strings" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Sally":
        return ("Sally" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Old Man Consequences":
        return ("Old Man Consequences" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Andrew":
        return ("Andrew" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Charles Calvin":
        return ("Charles Calvin" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Dog Man":
        return ("Dog Man" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Eevee":
        return ("Eevee" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Fox McCloud":
        return ("Fox McCloud" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Garfield":
        return ("Garfield" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Girlfriend":
        return ("Girlfriend" in multiworld.worlds[player].options.nightguard_select.value)    
    if category_name == "Grike":
        return ("Grike" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Hornet":
        return ("Hornet" in multiworld.worlds[player].options.nightguard_select.value)    
    if category_name == "Kasane Teto":
        return ("Kasane Teto" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Muffin":
        return ("Muffin" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Nebula Seiun":
        return ("Nebula Seiun" in multiworld.worlds[player].options.nightguard_select.value)    
    if category_name == "Niko":
        return ("Niko" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Ori":
        return ("Ori" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Phantom":
        return ("Phantom" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Sonic":
        return ("Sonic" in multiworld.worlds[player].options.nightguard_select.value)
    if category_name == "Uzi Doorman":
        return ("Uzi Doorman" in multiworld.worlds[player].options.nightguard_select.value)    
    if category_name == "Wario":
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
