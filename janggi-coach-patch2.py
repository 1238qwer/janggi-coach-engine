"""janggi-coach, second patch (after janggi-coach-patch.py): the game app's rule that a side whose
pieces are worth 10 points or less loses at once (한 counts 1.5 points of komi).

UCI options:
  PointsRule   0/1  the rule itself, in the search (default 1)
  PointsWeight 0..  evaluation: the closer a side gets to the line, the more each point is worth
"""
import sys
d = sys.argv[1] + '/src/'


def edit(f, a, b):
    s = open(d + f, encoding='latin-1', newline='').read()
    crlf = '\r\n' in s
    s = s.replace('\r\n', '\n')
    assert s.count(a) == 1, (f, s.count(a), a[:60])
    s = s.replace(a, b)
    if crlf:
        s = s.replace('\n', '\r\n')
    open(d + f, 'w', encoding='latin-1', newline='').write(s)


edit('position.h', '''  Value material_counting_result() const;
''', '''  Value material_counting_result() const;
  int janggi_points2(Color c) const; // janggi-coach: game-app points x2, with komi for black
''')
edit('position.h', '''inline bool Position::is_immediate_game_end() const {''', '''extern int PointsRule, PointsWeight; // janggi-coach

inline int Position::janggi_points2(Color c) const {
  return 2 * (13 * count(c, ROOK) + 7 * count(c, JANGGI_CANNON) + 5 * count(c, HORSE)
              + 3 * count(c, JANGGI_ELEPHANT) + 3 * count(c, WAZIR) + 2 * count(c, SOLDIER))
         + (c == BLACK ? 3 : 0);
}

inline bool Position::is_immediate_game_end() const {''')
edit('position.cpp', '''bool Position::is_immediate_game_end(Value& result, int ply) const {
''', '''int PointsRule = 1, PointsWeight = 0; // janggi-coach

bool Position::is_immediate_game_end(Value& result, int ply) const {

  // janggi-coach: the side that just lost a piece loses if it has 10 points or less left
  if (PointsRule && var->materialCounting == JANGGI_MATERIAL && st->capturedPiece
      && janggi_points2(sideToMove) <= 20)
  {
      result = mated_in(ply);
      return true;
  }
''')
edit('evaluate.cpp', '''  // Guarantee evaluation does not hit the virtual win/loss range
  if (pos.two_boards()''', '''  // janggi-coach: 10 points or less loses, so near that line every point counts more
  if (PointsWeight && pos.material_counting() == JANGGI_MATERIAL)
  {
      auto pen = [&](Color c) { int d = std::max(0, 40 - (pos.janggi_points2(c) - 20)); return d * d; };
      Color us = pos.side_to_move();
      v += Value(PointsWeight * (pen(~us) - pen(us)) / 16);
  }

  // Guarantee evaluation does not hit the virtual win/loss range
  if (pos.two_boards()''')
edit('ucioption.cpp', '''  o["Threads"]               << Option(1, 1, 512, on_threads);
''', '''  o["Threads"]               << Option(1, 1, 512, on_threads);
  o["PointsRule"]            << Option(1, 0, 1, [](const Option& v) { PointsRule = int(v); });
  o["PointsWeight"]          << Option(0, 0, 64, [](const Option& v) { PointsWeight = int(v); });
''')
print('patched')
