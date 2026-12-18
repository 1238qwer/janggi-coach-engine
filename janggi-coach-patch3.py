"""janggi-coach, third patch (after janggi-coach-patch2.py): the game decided by points at move 200
is scored by how many points apart the sides are, not as a plain mate. With a plain mate every move
of a side that is behind looked equally lost, so it passed and gave away pieces; now it keeps the gap
as small as it can (and the side ahead keeps it as large as it can).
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


edit('position.cpp', '''      result = convert_mate_value(material_counting_result(), ply);
      return true;
  }

  // n-move rule''', '''      if (var->materialCounting == JANGGI_MATERIAL)
      {
          // janggi-coach: a won (lost) game, better (worse) the more points apart
          int gap = janggi_points2(sideToMove) - janggi_points2(~sideToMove);
          result = Value(gap > 0 ? VALUE_KNOWN_WIN + 40 * std::min(gap, 120)
                                 : -VALUE_KNOWN_WIN - 40 * std::min(-gap, 120));
      }
      else
          result = convert_mate_value(material_counting_result(), ply);
      return true;
  }

  // n-move rule''')
print('patched')
