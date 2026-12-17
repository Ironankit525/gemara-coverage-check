# Run with Ruby and CUE v0.15.4 on PATH. The argument is a trusted, pinned spec checkout.
require 'yaml'
require 'open3'
Dir.chdir(ARGV.fetch(0))
rows = YAML.safe_load(File.read('test/test-data/fixtures.yaml')).fetch('fixtures')
kinds = %w[GuidanceCatalog CapabilityCatalog ThreatCatalog ControlCatalog Policy EvaluationLog AuditLog]
kinds.each do |kind|
  counts = Hash.new(0)
  rows.select { |row| row['definition'] == '#' + kind }.each do |row|
    _, errors, status = Open3.capture3('cue','vet','-c','-d',row['definition'],'.',*row['files'])
    expected = row['schema']['expect']
    abort "Mismatch #{row['files']} #{errors}" unless status.success? == (expected == 'ok')
    counts[expected] += 1
  end
  puts "#{kind}   accepted #{counts['ok']}   rejected #{counts['invalid']}"
end
