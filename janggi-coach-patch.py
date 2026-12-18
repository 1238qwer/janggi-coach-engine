import sys
d=sys.argv[1]+'/src/'
def edit(f,a,b):
    s=open(d+f,encoding='latin-1',newline='').read()
    crlf='\r\n' in s
    s=s.replace('\r\n','\n')
    assert s.count(a)==1,(f,s.count(a))
    s=s.replace(a,b)
    if crlf: s=s.replace('\n','\r\n')
    open(d+f,'w',encoding='latin-1',newline='').write(s)
edit('position.cpp','''  // n-move rule
  if (n_move_rule() && st->rule50''','''  // janggi-coach: with material counting the game ends after a total number of moves
  // (counted from the start of the game, captures do not restart the count)
  if (n_move_rule() && var->materialCounting && gamePly >= 2 * n_move_rule()
      && (!checkers() || MoveList<LEGAL>(*this).size()))
  {
      result = convert_mate_value(material_counting_result(), ply);
      return true;
  }

  // n-move rule
  if (n_move_rule() && !var->materialCounting && st->rule50''')
edit('evaluate.cpp','''      v = v * (2 * pos.n_move_rule() - pos.rule50_count()) / (2 * pos.n_move_rule());
      if (pos.material_counting())
          v += pos.material_counting_result() / (10 * std::max(2 * pos.n_move_rule() - pos.rule50_count(), 1));''','''      if (pos.material_counting())
      {
          // janggi-coach: the closer the move limit, the more the points decide
          int left = std::max(2 * pos.n_move_rule() - pos.game_ply(), 1);
          v = v * std::min(left, 40) / 40 + pos.material_counting_result() / (10 * left);
      }
      else
          v = v * (2 * pos.n_move_rule() - pos.rule50_count()) / (2 * pos.n_move_rule());''')
edit('search.cpp','VALUE_MATE - v > 99 - r50c)','VALUE_MATE - v > 199 - r50c)')
edit('search.cpp','VALUE_MATE + v > 99 - r50c)','VALUE_MATE + v > 199 - r50c)')
print('patched')
