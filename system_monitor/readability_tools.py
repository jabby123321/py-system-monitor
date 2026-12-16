
def to_human_readable_units(
  num_bytes: int, 
  sig_fig: int = 3,
  additional_suffix: str = "") -> str:
  """convert an input integer of bytes to a human readable value

  Convert a number of bytes to a human readable string eg 3123048 becomes
  2.98MiB
  
  Arguments:
  bytes (int): input bytes to return as human readable value
  sig_fig (int):  amount of significant figures for the output default 3
  additional_suffix (str):  an additional suffix ex '/s' to be added to the
                            end of the return string default none

  Returns:
  human readable string: returns human readable string for instance 3.14 KiB
  """

  def __determine_base(bytes: int) -> tuple[int,str]:
    if bytes < 1024:
      return 0,"B"
    if bytes < 1024 ** 2:
      return 1,"KiB"
    if bytes < 1024 ** 3:
      return 2,"MiB"
    if bytes < 1024 ** 4:
      return 3,"GiB"
    if bytes < 1024 ** 5:
      return 4,"TiB"
    if bytes < 1024 ** 6:
      return 5,"PiB"
    else:
      return 6,"EiB"
    
  order_of_magnitude, symbol = __determine_base(num_bytes)

  scaled_value: float = num_bytes / (1024 ** order_of_magnitude)

  return f"{scaled_value:.{sig_fig}g}{symbol}{additional_suffix}"