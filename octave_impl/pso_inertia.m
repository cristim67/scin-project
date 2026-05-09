function [best_f, best_x, hist] = pso_inertia(dim, n_particles, max_iter, seed, func_name)
  rng(seed);
  [lo, hi] = bounds_for(func_name);

  w_max = 0.9;
  w_min = 0.4;
  c1 = 1.49618;
  c2 = 1.49618;

  x = lo + (hi - lo) * rand(n_particles, dim);
  v = (rand(n_particles, dim) * 2 - 1) .* (hi - lo);

  fitness = zeros(n_particles, 1);
  for i = 1:n_particles
    fitness(i) = eval_obj(func_name, x(i, :));
  endfor

  pbest = x;
  pbest_val = fitness;
  [gbest_val, g_idx] = min(pbest_val);
  gbest = x(g_idx, :);
  hist = zeros(max_iter + 1, 1);
  hist(1) = gbest_val;

  for it = 1:max_iter
    if max_iter > 1
      w = w_max - (w_max - w_min) * ((it - 1) / (max_iter - 1));
    else
      w = w_max;
    endif
    r1 = rand(n_particles, dim);
    r2 = rand(n_particles, dim);
    v = w * v + c1 * r1 .* (pbest - x) + c2 * r2 .* (gbest - x);
    x = x + v;
    x = max(min(x, hi), lo);

    for i = 1:n_particles
      fitness(i) = eval_obj(func_name, x(i, :));
    endfor

    improved = fitness < pbest_val;
    pbest(improved, :) = x(improved, :);
    pbest_val(improved) = fitness(improved);
    [mn, gi] = min(pbest_val);
    if mn < gbest_val
      gbest_val = mn;
      gbest = pbest(gi, :);
    endif
    hist(it + 1) = gbest_val;
  endfor

  best_f = gbest_val;
  best_x = gbest;
endfunction
