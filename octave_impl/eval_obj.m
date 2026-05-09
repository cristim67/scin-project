function y = eval_obj(name, x)
  switch name
    case "sphere"
      y = sum(x .^ 2);
    case "rastrigin"
      A = 10;
      n = length(x);
      y = A * n + sum(x .^ 2 - A * cos(2 * pi * x));
    case "ackley"
      a = 20;
      b = 0.2;
      c = 2 * pi;
      n = length(x);
      y = -a * exp(-b * sqrt(sum(x .^ 2) / n)) - exp(sum(cos(c * x)) / n) + a + exp(1);
    otherwise
      error("unknown function");
  endswitch
endfunction
