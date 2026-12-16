import pytest
from system_monitor import readability_tools

def test_human_readable_units_bases():
  assert  readability_tools.to_human_readable_units(1)\
    == "1B"
  assert  readability_tools.to_human_readable_units(1024)\
    == "1KiB"
  assert  readability_tools.to_human_readable_units(1024 ** 2)\
    == "1MiB"
  assert  readability_tools.to_human_readable_units(1024 ** 3)\
    == "1GiB"
  assert  readability_tools.to_human_readable_units(1024 ** 4)\
    == "1TiB"
  assert  readability_tools.to_human_readable_units(1024 ** 5)\
    == "1PiB"
  assert  readability_tools.to_human_readable_units(1024 ** 6)\
    == "1EiB"
  
def test_human_readable_units_sig_fig():
  assert  readability_tools.to_human_readable_units(1025)\
    == "1KiB"
  assert  readability_tools.to_human_readable_units(1126)\
    == "1.1KiB"
  assert  readability_tools.to_human_readable_units(1147)\
    == "1.12KiB"
  assert  readability_tools.to_human_readable_units(1150)\
    == "1.12KiB"
  
  assert  readability_tools.to_human_readable_units(1025, sig_fig=1)\
    == "1KiB"
  assert  readability_tools.to_human_readable_units(1126, sig_fig=1)\
    == "1KiB"
  assert  readability_tools.to_human_readable_units(1147, sig_fig=1)\
    == "1KiB"
  assert  readability_tools.to_human_readable_units(1150, sig_fig=1)\
    == "1KiB"
  
  assert  readability_tools.to_human_readable_units(1150, sig_fig=4)\
    == "1.123KiB"
  

def test_human_readable_units_additional_suffix():
  assert  readability_tools.to_human_readable_units(1)\
    == "1B"
  assert  readability_tools.to_human_readable_units(1024,
   additional_suffix="/s") == "1KiB/s"
  assert  readability_tools.to_human_readable_units(1024 ** 2,
   additional_suffix="/s") == "1MiB/s"
  assert  readability_tools.to_human_readable_units(1024 ** 3,
    additional_suffix="/s") == "1GiB/s"
  assert  readability_tools.to_human_readable_units(1024 ** 4,
    additional_suffix="/s") == "1TiB/s"
  assert  readability_tools.to_human_readable_units(1024 ** 5,
    additional_suffix="/s") == "1PiB/s"
  assert  readability_tools.to_human_readable_units(1024 ** 6,
    additional_suffix="/s") == "1EiB/s"
  