vim.g.mapleader = " "
vim.g.maplocalleader = " "
vim.g.python3_host_prog = "/home/peter/.venv/nvim/bin/python3"
vim.o.number = true
vim.o.relativenumber = true
-- vim.o.background = "dark"
vim.o.expandtab = true
vim.o.cursorline = true
vim.opt.mouse = ""

vim.g.clipboard = {
  name =  "myClipboard",
  copy = {
    ["+"] = "xclip -selection clipboard",
    ["*"] = "xclip -selection primary",
  },
  paste = {
    ["+"] = "xclip -selection clipboard -o",
    ["*"] = "xclip -selection primary -o",
  },
  cache_enabled = 1,
}

vim.api.nvim_create_user_command("Ctags", "!rg --files | ctags -R --links=no -L -", {})

vim.keymap.set("n", "<leader>qw", ":q<cr>")
vim.keymap.set('n', '<leader>bd', ':bdelete<CR>', { desc = 'Delete buffer' })
vim.keymap.set('n', '<leader>qa', ':qa<CR>', { desc = 'Quit all' })
vim.keymap.set("n", "<leader>e", ":Oil<cr>")
vim.keymap.set("n", "<leader>w", ":w<cr>")
vim.keymap.set("n", "<leader>/", ":noh<cr>")
vim.keymap.set("n", "<leader>cd", ":cd %:p:h<CR>:pwd<CR>")
vim.keymap.set("n", "<leader>n", ":set number!<cr>")
vim.keymap.set("n", "<leader>r", ":set relativenumber!<cr>")
vim.keymap.set("n", "<leader>l", ":set background=light<cr>")
vim.keymap.set("n", "<leader>d", ":set background=dark<cr>")
vim.keymap.set("n", "<leader>F", ":Neoformat<cr>")
vim.keymap.set("n", "<leader>bc", ":let @b=bufnr(@%)<cr>")
vim.keymap.set("n", "<leader>bp", ":exe('b'.@b)<cr>")
vim.keymap.set("n", "<leader>tn", ":tabnew<cr>")

vim.api.nvim_set_hl(0, "DiffAdd", {bg = "#20303b"})
vim.api.nvim_set_hl(0, "DiffDelete", {bg = "#37222c"})
vim.api.nvim_set_hl(0, "DiffChange", {bg = "#1f2231"})
vim.api.nvim_set_hl(0, "DiffText", {bg = "#394b70"})
--
-- Yank to system clipboard (Normal and Visual modes)
vim.keymap.set({ 'n', 'v' }, '<leader>y', '"+y', { desc = 'Yank to system clipboard' })
vim.keymap.set('n', '<leader>Y', '"+Y', { desc = 'Yank line to system clipboard' })

-- Paste from system clipboard (Normal and Visual modes)
vim.keymap.set({ 'n', 'v' }, '<leader>p', '"+p', { desc = 'Paste after from system clipboard' })
vim.keymap.set({ 'n', 'v' }, '<leader>P', '"+P', { desc = 'Paste before from system clipboard' })

vim.opt.backupcopy = "yes"

require("config.lazy")

vim.cmd[[colorscheme tokyonight-night]]

vim.filetype.add({
  extension = {
    tf = "terraform",
    tfvars = "terraform",
    tfstate = "json",
  },
})

vim.keymap.set('n', '<leader>qp', function()
  -- Read clipboard content ('+' or '*' register)
  local clipboard_content = vim.fn.getreg('+')

  -- Split clipboard string by newlines into a list of lines
  local lines = vim.split(clipboard_content, '\n', { plain = true })

  -- Populate the quickfix list
  vim.fn.setqflist({}, 'r', {
    title = 'Clipboard',
    lines = lines,
  })

  -- Open the quickfix window
  vim.cmd('cope')
end, { desc = 'Dump clipboard to quickfix and open' })

vim.api.nvim_create_autocmd("FileType", {
  pattern = "go",
  callback = function(ev)
    vim.opt_local.iskeyword:remove(".")

    -- Runtime ftplugin/go.vim runs `hor term` before restoring `iskeyword`,
    -- which restores it on the terminal buffer instead of the Go buffer.
    vim.api.nvim_buf_create_user_command(ev.buf, "GoKeywordPrg", function()
      local had_dot = vim.tbl_contains(vim.opt_local.iskeyword:get(), ".")
      if not had_dot then
        vim.opt_local.iskeyword:append(".")
      end
      local ok, word = pcall(vim.fn.expand, "<cword>")
      if not had_dot then
        vim.opt_local.iskeyword:remove(".")
      end
      if ok and word ~= "" then
        local dir = vim.fn.expand("%:h")
        if dir == "" then
          dir = "."
        end
        vim.cmd("hor term go doc -C " .. vim.fn.shellescape(dir) .. " " .. vim.fn.shellescape(word))
      end
    end, { nargs = "*" })
  end,
})

vim.keymap.set("n", "<leader>tw", function()
  local isk = vim.opt_local.iskeyword:get()
  local chars = { ".", "-" }

  if vim.tbl_contains(isk, ".") or vim.tbl_contains(isk, "-") then
    for _, ch in ipairs(chars) do
      vim.opt_local.iskeyword:remove(ch)
    end
    print("'.' and '-' removed from word boundaries")
  else
    for _, ch in ipairs(chars) do
      vim.opt_local.iskeyword:append(ch)
    end
    print("'.' and '-' added to word boundaries")
  end
end, { desc = "Toggle '.' and '-' in iskeyword" })

local orig_ts_start = vim.treesitter.start
vim.treesitter.start = function(...)
  pcall(orig_ts_start, ...)
end
