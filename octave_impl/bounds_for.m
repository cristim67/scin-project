function [lo, hi] = bounds_for(name)
  switch name
    case "rastrigin"
      lo = -5.12;
      hi = 5.12;
    case "ackley"
      lo = -32.768;
      hi = 32.768;
    otherwise
      lo = -5;
      hi = 5;
  endswitch
endfunction
