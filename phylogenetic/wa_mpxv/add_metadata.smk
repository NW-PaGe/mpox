rule add_metadata:
    input:
        metadata=build_dir + "/{build_name}/metadata.tsv",
    output:
        metadata=build_dir + "/{build_name}/metadata_with_state.tsv",
    shell:
        r"""
        python3 wa_mpxv/new_metadata_fields.py \
            --metadata {input.metadata} \
            --output {output.metadata}
        """

# Copy the export rule, replacing the metadata input with the version with state added
use rule export as export_with_state with:
    input:
        **{**dict(rules.export.input.items()), "metadata": rules.add_metadata.output.metadata}

# Prioritize the export_with_state rule over the export rule
ruleorder: export_with_state > export