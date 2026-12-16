%define upstream_name Thread-Conveyor

Name:		perl-%{upstream_name}
Version:	0.21
Release:	1
Summary:	Pass data structures between threads
License:	GPL+ or Artistic
Group:		Development/Perl
URL:		https://metacpan.org/dist/Thread-Conveyor
Source0:	https://cpan.metacpan.org/authors/id/L/LN/LNATION/%{upstream_name}-%{version}.tar.gz
BuildArch:	noarch
BuildRequires:	make
BuildRequires:	perl-devel
BuildRequires:	perl(ExtUtils::MakeMaker)
BuildRequires:	perl(Test::More)
BuildRequires:	perl(load)
BuildRequires:	perl(Thread::Serialize)
BuildRequires:	perl(Thread::Tie) >= 0.09
Requires:	perl(Thread::Tie) >= 0.09

%description
Thread::Conveyor moves data structures from one thread to another on a
first-in, first-out belt. Arrays, hashes, and throttled belts are included.

%prep
%setup -q -n %{upstream_name}-%{version}

%build
perl Makefile.PL INSTALLDIRS=vendor NO_PACKLIST=1 NO_PERLLOCAL=1
%make_build

%check
%make_build test

%install
%make_install

%files
%doc README CHANGELOG
%{perl_vendorlib}/Thread
%{_mandir}/man3/*
