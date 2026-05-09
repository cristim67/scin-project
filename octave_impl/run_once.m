#!/usr/bin/env octave-cli
% CLI: variant dim swarm iter seed function_name append_csv_path
% variant = canonical | inertia

args = argv();
if length(args) < 7
  error("usage: run_once.m canonical|inertia DIM SWARM ITER SEED FUNC OUTCSV");
endif

variant = args{1};
dim = str2double(args{2});
swarm = str2double(args{3});
iter = str2double(args{4});
seed = str2double(args{5});
func_name = args{6};
outcsv = args{7};

addpath(fileparts(mfilename("fullpath")));

tic;
switch variant
  case "canonical"
    [best_f, ~, ~] = pso_canonical(dim, swarm, iter, seed, func_name);
    impl = "canonical_octave";
  case "inertia"
    [best_f, ~, ~] = pso_inertia(dim, swarm, iter, seed, func_name);
    impl = "inertia_octave";
  otherwise
    error("variant must be canonical or inertia");
endswitch
elapsed = toc;

line = sprintf("%s,%s,%d,%d,%d,%.6f,%.10g,%d\n", ...
               impl, func_name, dim, swarm, iter, elapsed, best_f, seed);

fid = fopen(outcsv, "a");
if fid < 0
  error("cannot open %s", outcsv);
endif
fprintf(fid, "%s", line);
fclose(fid);
exit(0);
