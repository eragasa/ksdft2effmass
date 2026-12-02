# Retain the historical bibliography search path without copying the source
# or relaxing output security. The reader now uses explicit biblatex/Biber
# resource paths. Run latexmk from this protocol folder.
use Cwd qw(abs_path);
my $report_bibliography = abs_path('../technical-report');
die "Original technical-report bibliography folder is absent\n"
    unless defined $report_bibliography;
$ENV{'BIBINPUTS'} = $report_bibliography . ':' . ($ENV{'BIBINPUTS'} // '');
