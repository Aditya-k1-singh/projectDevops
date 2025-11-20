data "local_file" "pubkey" {
  filename = replace(var.public_key_path, "~", pathexpand("~"))
}

resource "aws_key_pair" "deployer" {
  key_name   = var.key_name
  public_key = data.local_file.pubkey.content
  tags       = var.tags
}
