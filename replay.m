% Regenerate two columns of Table 2 in PMC5038682 (Sensors 2016, 16(9), 1404).
% Runs in MATLAB and in GNU Octave.
%
% MATLAB's default generator (a fresh session, or rng('default')) is the Mersenne Twister seeded
% with 5489. Octave has no rng('default'), so the same Mersenne Twister state is loaded from
% mt19937_seed5489_state.txt (624 state words plus the position word, as Octave expects); the first
% two draws are then 0.8147 and 0.9058, MATLAB's well-known first values.

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end
first = rand(1, 2);                 % check: 0.8147 0.9058 (counted among the 45 earlier draws)
rand(43, 1);                        % the rest of the 45 earlier draws, not in the paper
m1 = 0.21 + 0.17*rand(12, 1);       % "CMC(2:1) Measurement #1", samples 1-12
rand(3, 1);                         % 3 draws, not in the paper
m5 = 0.21 + 0.17*rand(12, 1);       % "CMC(2:1) Measurement #5", samples 1-12

P = dlmread('table2.csv', ',', [1 0 12 4]);   % sample, #1, #5, #10, mean (samples 1-12)
fprintf('first draws: %.4f %.4f\n\n', first);
fprintf('%6s | %26s | %26s\n', 'sample', 'Measurement #1 (pub / gen)', 'Measurement #5 (pub / gen)');
for i = 1:12
  fprintf('%6d | %12.4f %13.4f | %12.4f %13.4f\n', P(i, 1), P(i, 2), m1(i), P(i, 3), m5(i));
end
ok = round(1e4*[m1 m5]) == round(1e4*P(:, 2:3));
fprintf('\n%d of %d published cells (Table 2, Measurement #1 and #5, samples 1-12) reproduced exactly at 4 decimals in MATLAB/Octave.\n', nnz(ok), numel(ok));
if nnz(ok) ~= numel(ok)
  exit(1);
end
