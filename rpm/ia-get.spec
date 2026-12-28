# The .rpm carries the files of the .deb. scripts/build-rpm.sh passes their
# directory as payload and the version as deb_version.
Name:           ia-get
Version:        %{deb_version}
Release:        1
Summary:        File downloader for archive.org
# ia-get's own code is MIT; the others belong to the bundled Rust crates.
License:        MIT AND Apache-2.0 AND BSD-3-Clause AND CDLA-Permissive-2.0 AND ISC AND MPL-2.0 AND Unicode-3.0
URL:            https://github.com/L-K-M/ia-get

%description
Pass the URL of an archive.org details page you want to download and ia-get
will automatically get the XML metadata and download all files to the current
working directory.

%install
mkdir -p %{buildroot}
cp -a %{payload}/. %{buildroot}/

%files
%{_bindir}/ia-get
%dir %{_datadir}/doc/ia-get
%doc %{_datadir}/doc/ia-get/README.md
%license %{_datadir}/doc/ia-get/copyright
%license %{_datadir}/doc/ia-get/Rust-Licenses.html
%license %{_datadir}/doc/ia-get/Third-Party-Notices.txt
