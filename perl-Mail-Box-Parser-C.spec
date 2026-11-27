#
# Conditional build:
%bcond_without	tests	# do not perform "make test"

%define		pdir	Mail
%define		pnam	Box-Parser-C
Summary:	Mail::Box::Parser::C - reading messages from file using C (XS)
Summary(pl.UTF-8):	Mail::Box::Parser::C - czytanie wiadomości z pliku z użyciem C (XS)
Name:		perl-Mail-Box-Parser-C
Version:	3.012
Release:	1
License:	GPL v1+ or Artistic
Group:		Development/Languages/Perl
Source0:	https://www.cpan.org/modules/by-authors/id/M/MA/MARKOV/%{pdir}-%{pnam}-%{version}.tar.gz
# Source0-md5:	01383fd95b091d0b9697fb7bcd85bd9a
URL:		https://metacpan.org/dist/Mail-Box-Parser-C
BuildRequires:	perl-devel >= 1:5.8.0
BuildRequires:	rpm-perlprov >= 4.1-13
%if %{with tests}
BuildRequires:	perl-Mail-Message
%endif
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
The Mail::Box::Parser::C implements parsing of messages in ANSI C,
using Perl's XS extension facility.

%description -l pl.UTF-8
Moduł Mail::Box::Parser::C jest implementacją analizowania wiadomości
w ANSI C przy użyciu perlowego rozszerzenia XS.

%prep
%setup -q -n %{pdir}-%{pnam}-%{version}

%build
%{__perl} Makefile.PL \
	INSTALLDIRS=vendor
%{__make}

%{?with_tests:%{__make} test}

%install
rm -rf $RPM_BUILD_ROOT

%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc ChangeLog README.md
%dir %{perl_vendorarch}/Mail
%dir %{perl_vendorarch}/Mail/Box
%dir %{perl_vendorarch}/Mail/Box/Parser
%{perl_vendorarch}/Mail/Box/Parser/*.pm
%{perl_vendorarch}/Mail/Box/Parser/*.pod
%dir %{perl_vendorarch}/auto/Mail
%dir %{perl_vendorarch}/auto/Mail/Box
%dir %{perl_vendorarch}/auto/Mail/Box/Parser
%dir %{perl_vendorarch}/auto/Mail/Box/Parser/C
%attr(755,root,root) %{perl_vendorarch}/auto/Mail/Box/Parser/C/*.so
%{_mandir}/man3/*
