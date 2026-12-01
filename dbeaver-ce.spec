%global debug_package %{nil}
%global __strip /bin/true
%global __requires_exclude_from ^%{_datadir}/dbeaver-ce/.*$

Name:           dbeaver-ce
Version:        26.3.0
Release:        1%{?dist}
Summary:        Universal Database Manager and SQL Client
License:        Apache-2.0
URL:            https://dbeaver.io/
Source0:        https://github.com/dbeaver/dbeaver/releases/download/%{version}/dbeaver-ce-%{version}-linux-x86_64.rpm
Source1:        https://github.com/dbeaver/dbeaver/releases/download/%{version}/dbeaver-ce-%{version}-linux-aarch64.rpm
ExclusiveArch:  x86_64 aarch64

BuildRequires:  cpio
BuildRequires:  desktop-file-utils
BuildRequires:  rpm

%description
DBeaver Community Edition is a free and open source universal database manager
and SQL client.

%prep
%ifarch x86_64
%global upstream_rpm %{SOURCE0}
%global upstream_sha256 ce1a04b5a424b5eb67686f7876ea1cb0a85b6e7badc6ad5d10f1544afc96d894
%else
%global upstream_rpm %{SOURCE1}
%global upstream_sha256 116c697f4095fb6866724544d7453bb8cc08152930fb2b25fa1634c90486e9c5
%endif
echo "%{upstream_sha256}  %{upstream_rpm}" | sha256sum --check

%install
rpm2cpio %{upstream_rpm} | cpio --extract --make-directories --quiet --directory %{buildroot}
ln -snf ../share/dbeaver-ce/dbeaver %{buildroot}%{_bindir}/dbeaver-ce
find %{buildroot}%{_datadir}/dbeaver-ce -mindepth 1 -maxdepth 1 ! -name licenses \
    -printf '%{_datadir}/dbeaver-ce/%%f\n' > %{name}.files

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/dbeaver-ce.desktop

%files -f %{name}.files
%license %{_datadir}/dbeaver-ce/licenses
%{_bindir}/dbeaver-ce
%{_datadir}/applications/dbeaver-ce.desktop

%changelog
* Tue Dec 01 2026 OK <4374115+kappa8219@users.noreply.github.com> - 26.3.0-1
- Update to DBeaver CE 26.3.0

* Wed Nov 25 2026 OK <4374115+kappa8219@users.noreply.github.com> - 26.2.5.2-1
- Update to DBeaver CE 26.2.5.2

* Mon Nov 16 2026 OK <4374115+kappa8219@users.noreply.github.com> - 26.2.5-1
- Update to DBeaver CE 26.2.5

* Tue Oct 27 2026 OK <4374115+kappa8219@users.noreply.github.com> - 26.2.4-1
- Update to DBeaver CE 26.2.4

* Mon Oct 19 2026 OK <4374115+kappa8219@users.noreply.github.com> - 26.2.3-1
- Update to DBeaver Community Edition 26.2.3
