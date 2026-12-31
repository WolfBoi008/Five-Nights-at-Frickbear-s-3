# Object classes from AP that represent different types of options that you can create
from Options import Option, FreeText, NumericOption, Toggle, DefaultOnToggle, Choice, TextChoice, Range, NamedRange, OptionGroup, PerGameCommonOptions, Visibility, OptionList
# These helper methods allow you to determine if an option has been set, or what its value is, for any player in the multiworld
from ..Helpers import is_option_enabled, get_option_value
from typing import Type, Any


####################################################################
# NOTE: At the time that options are created, Manual has no concept of the multiworld or its own world.
#       Options are defined before the world is even created.
#
# Example of creating your own option:
#
#   class MakeThePlayerOP(Toggle):
#       """Should the player be overpowered? Probably not, but you can choose for this to do... something!"""
#       display_name = "Make me OP"
#
#   options["make_op"] = MakeThePlayerOP
#
#
# Then, to see if the option is set, you can call is_option_enabled or get_option_value.
#####################################################################


# To add an option, use the before_options_defined hook below and something like this:
#   options["total_characters_to_win_with"] = TotalCharactersToWinWith
#
class TotalCharactersToWinWith(Range):
    """Instead of having to beat the game with all characters, you can limit locations to a subset of character victory locations."""
    display_name = "Number of characters to beat the game with before victory"
    range_start = 10
    range_end = 50
    default = 50

class NightguardSelect(OptionList):
    """
    Choose which Nightguards you would like to add to your run.
    Simply delete the ones you don't want and they'll be removed from the Multiworld accordingly.
    Hint: While some Custom Nightguards are shown, there's also a handful that are hidden and can only be found in the Multiworld.
    (or cheating and looking at the Markdown file on the GitHub page)
    If you find them, then that means they're supported and you can make them part of your next Multiworld if you wish. Keep your eyes open!
    """
    valid_keys = (["Jeremy", "Mike", "Vanessa", "Fritz", "Vannabelle", "Michael", "The Boss", "Billy", "Clark Fixy", "Fredsweeper Frank", "Henry", "William", "Edwin", "Fiona", "Hudson", "Elizabeth", "Cassie", "Mary", "Strings", "Sally", "Old Man Consequences", "Amy", "Andrew", "Batman", "Charles Calvin", "Davdavmas", "Dog Man", "Dowser", "Eevee", "Fox McCloud", "Garfield", "Girlfriend", "Grike", "Hornet", "Karen", "Kasane Teto", "Magolor", "Muffin", "Nebula Seiun", "Niko", "Ori", "Phantom", "Sonic", "Uzi Doorman", "Wario"])
    default = (["Jeremy", "Mike", "Vanessa", "Fritz", "Vannabelle", "Michael", "The Boss", "Billy", "Clark Fixy", "Fredsweeper Frank", "Henry", "William", "Edwin", "Fiona", "Hudson", "Elizabeth", "Cassie", "Mary", "Strings", "Sally", "Old Man Consequences", "Andrew", "Charles Calvin", "Dog Man", "Dowser", "Eevee", "Fox McCloud", "Garfield", "Grike", "Niko", "Sonic"])

# This is called before any manual options are defined, in case you want to define your own with a clean slate or let Manual define over them
def before_options_defined(options: dict[str, Type[Option[Any]]]) -> dict[str, Type[Option[Any]]]:
    options["nightguard_select"] = NightguardSelect
    return options

# This is called after any manual options are defined, in case you want to see what options are defined or want to modify the defined options
def after_options_defined(options: Type[PerGameCommonOptions]):
    # To access a modifiable version of options check the dict in options.type_hints
    # For example if you want to change DLC_enabled's display name you would do:
    # options.type_hints["DLC_enabled"].display_name = "New Display Name"

    #  Here's an example on how to add your aliases to the generated goal
    # options.type_hints['goal'].aliases.update({"example": 0, "second_alias": 1})
    # options.type_hints['goal'].options.update({"example": 0, "second_alias": 1})  #for an alias to be valid it must also be in options
    options.type_hints["global_rounds"].visibility = Visibility.none
    options.type_hints["nightguard_specific_rounds"].visibility = Visibility.none
    options.type_hints["standard_presets"].visibility = Visibility.none
    options.type_hints["special_presets"].visibility = Visibility.none
    pass

# Use this Hook if you want to add your Option to an Option group (existing or not)
def before_option_groups_created(groups: dict[str, list[Type[Option[Any]]]]) -> dict[str, list[Type[Option[Any]]]]:
    # Uses the format groups['GroupName'] = [TotalCharactersToWinWith]
    return groups

def after_option_groups_created(groups: list[OptionGroup]) -> list[OptionGroup]:
    return groups
